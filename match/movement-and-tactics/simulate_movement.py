#!/usr/bin/env python3
"""
Nintendo Pocket Football Club — Simulateur 11v11 de Déplacement (Terrain Horizontal)

Fonctionnalités :
  - Terrain horizontal orienté comme dans le jeu (Ton équipe Bleue attaque Gauche -> Droite).
  - Tous les joueurs démarrent avec l'énergie à 100 % et toutes les stats en S (95/100),
    en Type Équilibré par défaut (modifiable joueur par joueur en cliquant sur son point).
  - Prise en compte réelle des stats (Vitesse, Endurance, Tir, Technique, Résistance)
    et de la fatigue de match (qui augmente uniquement en courant et ne redescend pas
    pendant la mi-temps, réduisant la vitesse au-delà du seuil d'endurance).
  - Deux modes :
      1. Mi-temps complète (45 min) : 1re mi-temps (00:00->45:00) ou 2e mi-temps (45:00->90:00),
         avec chronomètre, score, enchaînement automatique des remises en jeu, et option
         "Pause aux arrêts de jeu" (désactivée par défaut) permettant de rejouer la séquence
         précédente et de changer la suite du match.
      2. Action unique : Engagement, Corner, Coup franc, Pénalty, Touche, Dégagement.
  - Présentation épurée : option "Masquer les numéros", joueur observé en jaune vif,
    carte de chaleur (carrés jaunes comme dans le jeu), zone privilégiée fixe réglable à la souris,
    et timeline complète (Play/Pause, avancer/reculer, curseur).

Lancement :
  python simulate_movement.py         # Interface graphique
  python simulate_movement.py --cli   # Test rapide en ligne de commande
"""

import argparse
import copy
import math
import random
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

# Dimensions internes du terrain :
# Dans le moteur : Y in [-12288, +12288] = longueur (axe Gauche -> Droite à l'écran)
#                  X in [-8192, +8192]   = largeur  (axe Haut -> Bas à l'écran)
PITCH_HALF_W = 8192.0
PITCH_HALF_L = 12288.0
GOAL_HALF_W = 1208.0

# 12 comportements sans ballon (français clair)
BEHAVIOR_FR = [
    ("Défense de zone",         "Garde sa zone de formation et suit tout adversaire qui y entre."),
    ("Marquage individuel",     "Colle de près son adversaire assigné pour l'empêcher de recevoir."),
    ("Pressing sur le porteur", "Fonce sur le porteur du ballon côté but pour le gêner ou tacler."),
    ("Contre de tir / Couv.",   "Se place dans l'angle de tir laissé ouvert par son gardien."),
    ("Interception de passe",   "Se place entre le ballon et un receveur adverse pour couper la passe."),
    ("Soutien / Angle passe",   "Se rapproche à 45° du porteur pour offrir une passe courte facile."),
    ("Jeu en triangle",         "Forme un triangle à ~60° avec ses deux coéquipiers les plus proches."),
    ("Se démarquer",            "S'éloigne brusquement du défenseur le plus proche pour trouver un espace."),
    ("Débordement / Montée",    "Accélère vers l'avant au-delà du ballon en restant dans son couloir."),
    ("Course leurre",           "Alterne décrochage et appel diagonal pour aspirer les défenseurs."),
    ("Appel en profondeur",     "Se cale sur la ligne de hors-jeu pour partir dans le dos de la défense."),
    ("Appel dans la surface",   "Coupe vers l'axe et plonge dans la surface adverse pour finir l'action."),
]

# Les 12 Types de joueurs (noms français + poids w[0..11], DefAw, OffAw)
TYPE_PRESETS_FR: Dict[str, Tuple[List[int], int, int]] = {
    "Équilibré":   ([50, 50, 50, 50, 50,  50, 50, 50, 50, 50, 50, 50], 50, 50),
    "Dynamique":   ([40, 62, 62, 42, 48,  72, 68, 50, 74, 52, 54, 42], 65, 65),
    "Travailleur": ([30, 82, 72, 45, 60,  68, 65, 45, 64, 48, 48, 40], 70, 55),
    "Autonome":    ([78, 32, 42, 68, 58,  38, 35, 72, 55, 62, 74, 78], 65, 70),
    "Capteur":     ([52, 68, 86, 76, 68,  38, 35, 35, 30, 30, 35, 30], 85, 40),
    "Soutien":     ([84, 34, 48, 86, 66,  42, 38, 35, 30, 32, 35, 30], 85, 40),
    "Colleur":     ([25, 95, 78, 48, 86,  35, 30, 35, 30, 35, 38, 28], 85, 40),
    "Zonier":      ([94, 32, 52, 78, 80,  40, 38, 35, 28, 30, 35, 25], 85, 40),
    "Meneur":      ([54, 40, 38, 52, 46,  48, 46, 76, 68, 74, 78, 66], 55, 80),
    "Sprinteur":   ([35, 38, 40, 35, 38,  45, 42, 62, 92, 86, 70, 62], 45, 80),
    "Stratège":    ([28, 48, 46, 34, 32,  92, 88, 58, 76, 48, 62, 30], 50, 85),
    "Buteur":      ([26, 32, 24, 30, 28,  32, 34, 90, 74, 68, 92, 96], 40, 90),
}

# Style de jeu dynamique : style 0..2 x [min<75, min>=75] x [mené, nul, +1, +2+]
POSTURE_TABLE = {
    0: ([0, 0, 0, 2], [1, 0, 2, 2]),  # Équilibré
    1: ([1, 0, 0, 0], [1, 1, 0, 2]),  # Offensif
    2: ([0, 2, 2, 2], [0, 0, 2, 2]),  # Défensif
}
ZONE_DROPBACK = {0: 4096.0, 1: 2048.0, 2: 7168.0}

SCENARIOS = ["Engagement", "Corner", "Coup franc", "Pénalty", "Touche", "Dégagement"]

# Formation 4-4-2 standard (repère équipe attaquant vers +Y)
FORMATION_442 = [
    (1,  "GB",     0.0, -11200.0),
    (2,  "DF", -5400.0,  -5800.0),
    (4,  "DF", -1900.0,  -6400.0),
    (5,  "DF",  1900.0,  -6400.0),
    (3,  "DF",  5400.0,  -5800.0),
    (7,  "MT", -5200.0,  -1200.0),
    (6,  "MT", -1700.0,  -2000.0),
    (8,  "MT",  1700.0,  -2000.0),
    (11, "MT",  5200.0,  -1200.0),
    (9,  "AT", -1800.0,   3200.0),
    (10, "AT",  1800.0,   3200.0),
]

# Constantes de temps pour une mi-temps (45 min de match simulées en ~900 ticks = 60 s à 15 FPS)
HALF_TICKS = 900
MATCH_SEC_PER_TICK = (45 * 60) / HALF_TICKS  # 3.0 secondes de chronomètre par tick


def clamp(v: float, lo: float, hi: float) -> float:
    return lo if v < lo else (hi if v > hi else v)


def dist2(ax: float, ay: float, bx: float, by: float) -> float:
    return (ax - bx) ** 2 + (ay - by) ** 2


@dataclass
class PlayerSpec:
    team: int             # 0 = Bleu (attaque vers +Y = Droite), 1 = Rouge (attaque vers -Y = Gauche)
    slot: int             # 0..10 (0 = GB)
    number: int
    pos: str
    form_x: float
    form_y: float
    ptype: str = "Équilibré"
    # Toutes les stats en rang S (95/100) par défaut
    kicking: int = 95
    speed: int = 95
    stamina: int = 95
    technique: int = 95
    toughness: int = 95
    jumping: int = 95
    willpower: int = 95
    watched: bool = False  # Surveillé par l'adversaire


@dataclass
class TeamTactics:
    zone_pos: int = 55     # 0..100 (ligne orange)
    zone_width: int = 50   # 0..100 (lignes rouges)
    play_style: int = 0    # 0=Équilibré, 1=Offensif, 2=Défensif


@dataclass
class PlayerFrame:
    x: float
    y: float
    tx: float
    ty: float
    ax: float
    ay: float
    fatigue: float         # 0..21600 (ne diminue pas pendant la mi-temps)
    energy_pct: int        # 0..100 %
    behavior: int          # -1=GB, -2=Porteur, 0..11=Sans ballon
    action_text: str


@dataclass
class SimFrame:
    tick: int
    match_seconds: float   # 0..2700 (1re MT) ou 2700..5400 (2e MT)
    score: Tuple[int, int] # (Bleu, Rouge)
    ball_x: float
    ball_y: float
    ball_owner: Optional[Tuple[int, int]]
    poss_team: int
    offside_blue: float
    event_text: str
    is_stoppage: bool      # True sur la frame d'un but ou d'une sortie de balle
    segment_id: int        # Indice de la séquence (pour "Rejouer la séquence précédente")
    players: List[List[PlayerFrame]]


@dataclass
class SegmentStart:
    segment_id: int
    start_frame_idx: int
    start_tick: int
    score: Tuple[int, int]
    scenario: str
    kick_team: int
    restart_xy: Tuple[float, float]
    fatigues: List[List[float]]
    seed: int


def build_default_teams() -> List[List[PlayerSpec]]:
    teams: List[List[PlayerSpec]] = [[], []]
    for slot, (num, pos, fx, fy) in enumerate(FORMATION_442):
        teams[0].append(PlayerSpec(team=0, slot=slot, number=num, pos=pos, form_x=fx, form_y=fy))
        teams[1].append(PlayerSpec(team=1, slot=slot, number=num, pos=pos, form_x=-fx, form_y=-fy))
    return teams


def score_diff_bucket(my_score: int, opp_score: int) -> int:
    diff = my_score - opp_score
    if diff < 0:
        return 0
    if diff == 0:
        return 1
    if diff == 1:
        return 2
    return 3


def compute_team_zone(
    tac: TeamTactics, ball_y: float, attack_dir: int, has_poss: bool,
    score_bucket: int, late_game: bool,
) -> Tuple[float, float, int]:
    posture = POSTURE_TABLE[tac.play_style][1 if late_game else 0][score_bucket]
    by_rel = ball_y * attack_dir
    base_line = int(7168 * tac.zone_pos / 100) - 9216
    ball_snap = (int(clamp(by_rel, -PITCH_HALF_L, PITCH_HALF_L) + 12288) // 1024) * 1024 - 12288
    v8 = max(-7168, ball_snap - 1024)
    if ball_snap < v8:
        v8 = ball_snap
    z_start = min(base_line, v8)
    if has_poss or posture == 1:
        push = min(-1024, ball_snap - ZONE_DROPBACK[posture])
        z_start = max(z_start, push)
        raw_scale = int((ball_snap - z_start) * 16.0 / 1000.0)
        z_scale = clamp(max(raw_scale, (tac.zone_width // 2) + 150), 100, 200)
    else:
        z_scale = clamp(tac.zone_width + 100, 100, 200)
    return float(z_start), float(z_scale), posture


def effective_speed_and_energy(spec: PlayerSpec, fatigue: float) -> Tuple[float, int, bool]:
    """
    Reproduit les règles de fatigue du moteur :
      - La fatigue augmente uniquement en courant (0..21600) et ne redescend pas dans la mi-temps.
      - Au-delà de stamina_pool, la vitesse décroît progressivement jusqu'à ~55 %.
      - Au-delà de stamina_pool + 3600, le joueur tombe en marche lente et peut s'arrêter pour souffler.
    """
    base_v = (36.0 + 0.52 * spec.speed) * 2.2
    # Pour une stat Endurance en S (95), le réservoir couvre presque toute la mi-temps avant déclin
    stamina_pool = 3200.0 + 115.0 * spec.stamina
    exhaust_lim = stamina_pool + 3600.0
    energy_pct = int(clamp(round(100.0 * (1.0 - fatigue / exhaust_lim)), 0, 100))
    if fatigue > exhaust_lim:
        return 16.0 * 2.2, 0, True
    if fatigue > stamina_pool:
        frac = clamp((fatigue - stamina_pool) / 3600.0, 0.0, 1.0)
        return base_v * (1.0 - 0.45 * frac), energy_pct, False
    return base_v, energy_pct, False


def choose_offball_behavior(
    rng: random.Random, spec: PlayerSpec, in_poss: bool,
    px: float, py: float, bx: float, by: float, attack_dir: int,
    assigned_opp_watched: bool, def_flags: Tuple[bool, bool, bool],
) -> int:
    w, _, _ = TYPE_PRESETS_FR[spec.ptype]
    if in_poss:
        eff = list(w[5:12])
        dx_t = (px - bx) / 256.0
        dy_t = ((py - by) * attack_dir) / 256.0
        if dx_t * dx_t + dy_t * dy_t > 576:
            eff[0] = 0
            eff[1] = 0
        if dy_t < -4:
            eff[2] = 0
            eff[4] = 0
            eff[5] = 0
        nz = [v for v in eff if v > 0]
        if not nz:
            return 8
        mn = min(nz)
        norm = [(v - mn + 20) if v > 0 else 0 for v in eff]
        return 5 + rng.choices(range(7), weights=norm, k=1)[0]
    else:
        if assigned_opp_watched:
            return 1
        f_press, f_block, f_inter = def_flags
        if not (f_press or f_block or f_inter):
            return 1 if w[0] < w[1] else 0
        eff = list(w[0:5])
        if w[0] >= w[1]:
            eff[1] = 0
        else:
            eff[0] = 0
        if not f_press:
            eff[2] = 0
        if not f_block:
            eff[3] = 0
        if not f_inter:
            eff[4] = 0
        nz = [v for v in eff if v > 0]
        if not nz:
            return 0
        mn = min(nz)
        norm = [(v - mn + 20) if v > 0 else 0 for v in eff]
        return rng.choices(range(5), weights=norm, k=1)[0]


def compute_offball_target(
    beh: int, spec: PlayerSpec,
    px: float, py: float, ax: float, ay: float,
    bx: float, by: float, attack_dir: int, offside_rel: float,
    assigned_opp_pos: Tuple[float, float],
    opp_positions: List[Tuple[float, float]],
    tm_positions: List[Tuple[float, float]],
    own_gk: Tuple[float, float],
) -> Tuple[float, float]:
    _, def_aw, off_aw = TYPE_PRESETS_FR[spec.ptype]
    d = float(attack_dir)

    if beh in (0, 1):
        scale_x = clamp((ay * d + 12288.0) / 24576.0 * 0.5 + 0.5, 0.5, 1.0)
        tx, ty = ax * scale_x, ay
        if beh == 1:
            ox, oy = assigned_opp_pos
            return clamp(ox * 0.92, -PITCH_HALF_W, PITCH_HALF_W), clamp(oy - 550.0 * d, -PITCH_HALF_L, PITCH_HALF_L)
        nearest = min(opp_positions, key=lambda o: dist2(o[0], o[1], tx, ty))
        if dist2(nearest[0], nearest[1], tx, ty) <= 3072.0 ** 2:
            return nearest[0], clamp(nearest[1] - 550.0 * d, -PITCH_HALF_L, PITCH_HALF_L)
        return tx, ty

    if beh == 2:
        ang = math.atan2(by - (-PITCH_HALF_L * d), bx)
        r = 550.0 + (100 - def_aw) * 6.0
        return clamp(bx - math.cos(ang) * r, -PITCH_HALF_W, PITCH_HALF_W), clamp(by - math.sin(ang) * r, -PITCH_HALF_L, PITCH_HALF_L)

    if beh == 3:
        if py * d > by * d - 512.0:
            return clamp(bx * 0.4, -4000, 4000), -11000.0 * d
        a_l = math.atan2(-PITCH_HALF_L * d - by, -GOAL_HALF_W - bx)
        a_r = math.atan2(-PITCH_HALF_L * d - by, GOAL_HALF_W - bx)
        a_gk = math.atan2(own_gk[1] - by, own_gk[0] - bx)
        t = def_aw / 100.0
        a_blk = (a_r * t + a_l * (1 - t)) if abs(a_gk - a_l) <= abs(a_r - a_gk) else (a_l * t + a_r * (1 - t))
        proj = max(1200.0, math.hypot(px - bx, py - by) * 0.85)
        return clamp(bx + math.cos(a_blk) * proj, -PITCH_HALF_W, PITCH_HALF_W), clamp(by + math.sin(a_blk) * proj, -12124, 12124)

    if beh == 4:
        others = [o for o in opp_positions if dist2(o[0], o[1], bx, by) > 600 ** 2] or opp_positions
        tgt = min(others, key=lambda o: dist2(o[0], o[1], px, py))
        return clamp((bx + tgt[0]) * 0.5, -PITCH_HALF_W, PITCH_HALF_W), clamp((by + tgt[1]) * 0.5 - 1280.0 * d, -PITCH_HALF_L, PITCH_HALF_L)

    def clamp_offside(y_val: float) -> float:
        return clamp(y_val, -PITCH_HALF_L, offside_rel) if d > 0 else clamp(y_val, -offside_rel, PITCH_HALF_L)

    if beh == 5:
        a_pl = math.atan2(py - by, px - bx)
        a_gl = math.atan2(PITCH_HALF_L * d - by, -bx)
        a_gl += (-math.pi / 4.0 if (px - bx) * d > 0 else math.pi / 4.0)
        a_mid = math.atan2(math.sin(a_pl) + math.sin(a_gl), math.cos(a_pl) + math.cos(a_gl))
        return clamp(bx + math.cos(a_mid) * 2560.0, -7680, 7680), clamp_offside(by + math.sin(a_mid) * 2560.0)

    if beh == 6:
        tms = sorted(tm_positions, key=lambda m: dist2(m[0], m[1], ax, ay))[:2]
        if len(tms) < 2:
            return ax, clamp_offside(ay)
        a12 = math.atan2(tms[1][1] - tms[0][1], tms[1][0] - tms[0][0])
        a1a = math.atan2(ay - tms[0][1], ax - tms[0][0])
        sgn = 1.0 if math.sin(a1a - a12) >= 0 else -1.0
        ang = a12 + sgn * (math.pi / 3.0)
        return clamp(tms[0][0] + math.cos(ang) * 3072.0, -PITCH_HALF_W, PITCH_HALF_W), clamp_offside(tms[0][1] + math.sin(ang) * 3072.0)

    if beh == 7:
        nearest = min(opp_positions, key=lambda o: dist2(o[0], o[1], ax, ay))
        if dist2(nearest[0], nearest[1], ax, ay) <= 3072.0 ** 2:
            ang = math.atan2(ay - nearest[1], ax - nearest[0])
            return clamp(ax + math.cos(ang) * 3072.0, -7680, 7680), clamp_offside(ay + math.sin(ang) * 3072.0)
        return ax, clamp_offside(ay)

    if beh == 8:
        return ax, clamp_offside(by + 2048.0 * d)

    if beh == 9:
        if py * d + 3072.0 >= offside_rel:
            return px, clamp_offside(py - 3072.0 * d)
        dx = 3072.0 if ax >= px else -3072.0
        return clamp(px + dx, -PITCH_HALF_W, PITCH_HALF_W), clamp_offside(py + 3072.0 * d)

    if beh == 10:
        return clamp(ax * 0.85, -PITCH_HALF_W, PITCH_HALF_W), offside_rel * d

    if beh == 11:
        box_y = (7168.0 + 3072.0 * (off_aw / 100.0)) * d
        return ax * 0.5, clamp_offside(box_y)

    return ax, ay


def simulate_segment(
    teams: List[List[PlayerSpec]],
    tactics: List[TeamTactics],
    scenario: str,
    kick_team: int,
    restart_xy: Tuple[float, float],
    start_tick: int,
    max_end_tick: int,
    base_match_sec: float,
    score: Tuple[int, int],
    fatigues: List[List[float]],
    segment_id: int,
    seed: int,
) -> Tuple[List[SimFrame], Tuple[int, int], str, int, Tuple[float, float], List[List[float]]]:
    """
    Simule UNE séquence de jeu (depuis une remise en jeu jusqu'au prochain BUT, SORTIE DE BALLE ou fin de mi-temps).
    Retourne (frames, nouveau_score, prochain_scenario, prochain_kick_team, prochain_restart_xy, nouvelles_fatigues).
    """
    rng = random.Random(seed)
    pos = [[(p.form_x, p.form_y) for p in teams[t]] for t in range(2)]
    beh = [[-1 if s == 0 else 0 for s in range(11)] for _ in range(2)]
    beh_timer = [[0 for _ in range(11)] for _ in range(2)]
    fat = [list(fatigues[0]), list(fatigues[1])]

    d_k = 1.0 if kick_team == 0 else -1.0
    opp_k = 1 - kick_team
    bx, by = restart_xy
    bvx, bvy = 0.0, 0.0
    owner: Optional[Tuple[int, int]] = (kick_team, 9)
    poss_team = kick_team
    last_touch_team = kick_team
    kick_cooldown = 7
    event_text = f"{scenario} ({'Bleu' if kick_team == 0 else 'Rouge'})"

    # Placement initial selon le scénario et l'équipe qui remet en jeu
    if scenario == "Engagement":
        bx, by = 0.0, 0.0
        for s in range(1, 11):
            pos[0][s] = (pos[0][s][0], min(pos[0][s][1], -250.0))
            pos[1][s] = (pos[1][s][0], max(pos[1][s][1], 250.0))
        pos[kick_team][9] = (-300.0 * d_k, -120.0 * d_k)
        pos[kick_team][10] = (900.0 * d_k, -200.0 * d_k)
        owner = (kick_team, 9)

    elif scenario == "Corner":
        side = 1.0 if restart_xy[0] >= 0 else -1.0
        bx, by = side * 7950.0, d_k * 12050.0
        pos[kick_team][10] = (bx - side * 100.0, by - d_k * 100.0)
        pos[kick_team][9] = (-600.0 * side, 9400.0 * d_k)
        pos[kick_team][8] = (1400.0 * side, 8800.0 * d_k)
        pos[kick_team][7] = (-2400.0 * side, 8500.0 * d_k)
        pos[kick_team][6] = (400.0 * side, 6800.0 * d_k)
        pos[opp_k][0] = (200.0 * side, 11600.0 * d_k)
        for s in range(1, 9):
            pos[opp_k][s] = (clamp(pos[opp_k][s][0] * 0.55, -3600, 3600), clamp(8500.0 + (s % 4) * 700.0, 7200, 11100) * d_k)
        owner = (kick_team, 10)
        kick_cooldown = 9

    elif scenario == "Coup franc":
        bx, by = restart_xy
        pos[kick_team][8] = (bx, by - 120.0 * d_k)
        pos[kick_team][9] = (clamp(bx + 1200.0, -4500, 4500), clamp(by + 2800.0 * d_k, -11000, 11000))
        pos[kick_team][10] = (clamp(bx - 1600.0, -4500, 4500), clamp(by + 2600.0 * d_k, -11000, 11000))
        for idx, s in enumerate((6, 7, 8)):
            pos[opp_k][s] = (clamp(bx + (idx - 1) * 450.0, -7000, 7000), clamp(by + 1600.0 * d_k, -11000, 11000))
        owner = (kick_team, 8)
        kick_cooldown = 9

    elif scenario == "Pénalty":
        bx, by = 0.0, 9600.0 * d_k
        pos[kick_team][9] = (0.0, 9100.0 * d_k)
        pos[opp_k][0] = (0.0, 12050.0 * d_k)
        for s in range(1, 11):
            if s != 9:
                pos[kick_team][s] = (pos[kick_team][s][0] * 0.8, clamp(pos[kick_team][s][1] + 4800.0 * d_k, -7900, 7900))
            pos[opp_k][s] = (pos[opp_k][s][0] * 0.7, clamp(pos[opp_k][s][1] + 8500.0 * d_k, -7900, 7900))
        owner = (kick_team, 9)
        kick_cooldown = 10

    elif scenario == "Touche":
        side = 1.0 if restart_xy[0] >= 0 else -1.0
        bx = side * 8050.0
        by = clamp(restart_xy[1], -10800.0, 10800.0)
        taker = 4 if (side > 0) == (kick_team == 0) else 1
        pos[kick_team][taker] = (bx, by)
        pos[kick_team][6] = (bx - side * 2600.0, clamp(by - 600.0 * d_k, -10500, 10500))
        pos[kick_team][8] = (bx - side * 2200.0, clamp(by + 1400.0 * d_k, -10500, 10500))
        owner = (kick_team, taker)
        kick_cooldown = 8

    elif scenario == "Dégagement":
        bx, by = 0.0, -11000.0 * d_k
        pos[kick_team][0] = (0.0, -11300.0 * d_k)
        owner = (kick_team, 0)
        kick_cooldown = 8

    # Marquages par défaut (1v1 par proximité de formation)
    marks = [[0] * 11, [0] * 11]
    for t in range(2):
        used = set()
        for s in range(1, 11):
            best = min(
                (os for os in range(1, 11) if os not in used),
                key=lambda os: dist2(teams[t][s].form_x, teams[t][s].form_y, teams[1 - t][os].form_x, teams[1 - t][os].form_y),
            )
            marks[t][s] = best
            used.add(best)

    frames: List[SimFrame] = []
    cur_score = list(score)
    next_scenario = "Engagement"
    next_kick_team = 1 - kick_team
    next_xy = (0.0, 0.0)
    local_tick = 0

    for tick in range(start_tick, max_end_tick):
        match_sec = base_match_sec + tick * MATCH_SEC_PER_TICK
        late_game = (match_sec >= 75 * 60)

        sb0 = score_diff_bucket(cur_score[0], cur_score[1])
        sb1 = score_diff_bucket(cur_score[1], cur_score[0])
        z0_start, z0_scale, _ = compute_team_zone(tactics[0], by, +1, poss_team == 0, sb0, late_game)
        z1_start, z1_scale, _ = compute_team_zone(tactics[1], by, -1, poss_team == 1, sb1, late_game)

        red_ys = sorted([pos[1][s][1] for s in range(1, 11)], reverse=True)
        offside_blue = max(0.0, max(red_ys[0] if red_ys else 0.0, by))
        blue_ys = sorted([pos[0][s][1] for s in range(1, 11)])
        offside_red = max(0.0, max(-blue_ys[0] if blue_ys else 0.0, -by))

        anchors = [[(0.0, 0.0)] * 11 for _ in range(2)]
        for s in range(11):
            if s == 0:
                anchors[0][0] = (0.0, -11400.0)
                anchors[1][0] = (0.0, 11400.0)
            else:
                ay0 = clamp(z0_start + (6.0 * z0_scale * (teams[0][s].form_y + 8192.0)) / 800.0, -PITCH_HALF_L, PITCH_HALF_L)
                anchors[0][s] = (teams[0][s].form_x, ay0)
                ay1 = -clamp(z1_start + (6.0 * z1_scale * (-teams[1][s].form_y + 8192.0)) / 800.0, -PITCH_HALF_L, PITCH_HALF_L)
                anchors[1][s] = (teams[1][s].form_x, ay1)

        def_team = 1 - poss_team
        def_ranks = sorted(
            range(1, 11),
            key=lambda s: dist2(pos[def_team][s][0], pos[def_team][s][1], bx, by)
            + (576 * 256 * 256 if teams[poss_team][marks[def_team][s]].watched and owner != (poss_team, marks[def_team][s]) else 0),
        )
        press_set = set(def_ranks[:2])
        inter_set = set(def_ranks[1:5])
        block_set = set(def_ranks[:4])

        frame_players: List[List[PlayerFrame]] = [[], []]
        for t in range(2):
            d = 1 if t == 0 else -1
            in_poss = (t == poss_team)
            opp_t = 1 - t
            opp_list = [pos[opp_t][s] for s in range(1, 11)]
            off_rel = offside_blue if t == 0 else offside_red

            for s in range(11):
                spec = teams[t][s]
                px, py = pos[t][s]
                ax, ay = anchors[t][s]
                spd, epct, exhausted = effective_speed_and_energy(spec, fat[t][s])

                if s == 0:
                    gx = clamp(bx * 0.22, -GOAL_HALF_W * 0.9, GOAL_HALF_W * 0.9)
                    gy = -11600.0 if t == 0 else 11600.0
                    if owner == (t, 0):
                        tx, ty = px, py
                        act, cur_b = "Gardien — prépare le dégagement", -2
                    else:
                        tx, ty = gx, gy
                        act, cur_b = "Gardien — couvre sa ligne de but", -1
                    dd = math.hypot(tx - px, ty - py)
                    if dd > 1e-3:
                        step = min(dd, spd * 0.85)
                        px += (tx - px) / dd * step
                        py += (ty - py) / dd * step
                    pos[t][s] = (px, py)
                    frame_players[t].append(PlayerFrame(px, py, tx, ty, ax, ay, fat[t][s], epct, cur_b, act))
                    continue

                if owner == (t, s):
                    tx = clamp(px * 0.72, -5500, 5500)
                    ty = clamp(py + 3500.0 * d, -PITCH_HALF_L, PITCH_HALF_L)
                    if kick_cooldown <= 0:
                        drib_spd = spd * (0.78 + 0.14 * (spec.technique / 100.0))
                        dd = math.hypot(tx - px, ty - py)
                        if dd > 1e-3:
                            step = min(dd, drib_spd)
                            px += (tx - px) / dd * step
                            py += (ty - py) / dd * step
                            fat[t][s] = min(21600.0, fat[t][s] + 15.0)
                        pos[t][s] = (px, py)
                        bx, by = px, py + 120.0 * d
                    act = "Porteur du ballon — progresse vers le but"
                    frame_players[t].append(PlayerFrame(px, py, tx, ty, ax, ay, fat[t][s], epct, -2, act))
                    continue

                # Joueur de champ sans ballon -> IA exacte NPFC
                if beh_timer[t][s] <= 0:
                    m_slot = marks[t][s]
                    watched = teams[opp_t][m_slot].watched
                    dflags = (s in press_set, s in block_set, s in inter_set) if not in_poss else (False, False, False)
                    beh[t][s] = choose_offball_behavior(rng, spec, in_poss, px, py, bx, by, d, watched, dflags)
                    beh_timer[t][s] = rng.randint(14, 24)
                beh_timer[t][s] -= 1

                cur_b = beh[t][s]
                tx, ty = compute_offball_target(
                    cur_b, spec, px, py, ax, ay, bx, by, d, off_rel,
                    pos[opp_t][marks[t][s]], opp_list,
                    [pos[t][k] for k in range(1, 11) if k != s],
                    pos[t][0],
                )
                # Pause d'essoufflement si épuisé (1 chance / 20)
                if exhausted and rng.randint(0, 19) == 0:
                    act = "Épuisé — reprend son souffle"
                else:
                    dd = math.hypot(tx - px, ty - py)
                    if dd > 40.0:
                        step = min(dd, spd)
                        px = clamp(px + (tx - px) / dd * step, -PITCH_HALF_W, PITCH_HALF_W)
                        py = clamp(py + (ty - py) / dd * step, -PITCH_HALF_L, PITCH_HALF_L)
                        # Accumulation réelle de fatigue pendant la course
                        fat[t][s] = min(21600.0, fat[t][s] + (6.0 if exhausted else 14.0))
                    b_name, b_desc = BEHAVIOR_FR[cur_b]
                    act = f"{b_name} — {b_desc}"
                pos[t][s] = (px, py)
                _, epct, _ = effective_speed_and_energy(spec, fat[t][s])
                frame_players[t].append(PlayerFrame(px, py, tx, ty, ax, ay, fat[t][s], epct, cur_b, act))

        # Décisions du porteur & physique du ballon
        if kick_cooldown > 0:
            kick_cooldown -= 1

        is_stoppage = False
        if owner is not None and kick_cooldown <= 0:
            ot, os = owner
            sp_o = teams[ot][os]
            ox, oy = pos[ot][os]
            d = 1.0 if ot == 0 else -1.0
            dist_goal = math.hypot(ox, PITCH_HALF_L * d - oy)
            kick_pow = 620.0 + 1.8 * sp_o.kicking  # Stat Tir (S=95 -> ~790)

            if local_tick <= 14 and scenario == "Pénalty" and owner == (kick_team, 9):
                aim_x = rng.choice([-900.0, 900.0, 0.0])
                ang = math.atan2(PITCH_HALF_L * d - by, aim_x - bx)
                bvx, bvy = math.cos(ang) * kick_pow, math.sin(ang) * kick_pow
                owner = None
                last_touch_team = ot
                event_text = "Tir de pénalty !"
            elif local_tick <= 14 and scenario == "Corner" and owner == (kick_team, 10):
                tx_c, ty_c = rng.uniform(-1300, 1300), rng.uniform(8600, 10600) * d
                ang = math.atan2(ty_c - by, tx_c - bx)
                bvx, bvy = math.cos(ang) * 580.0, math.sin(ang) * 580.0
                owner = None
                last_touch_team = ot
                event_text = "Centre sur corner !"
            elif local_tick <= 14 and scenario == "Dégagement" and owner == (kick_team, 0):
                tx_c, ty_c = rng.uniform(-3800, 3800), rng.uniform(-1000, 3000) * d
                ang = math.atan2(ty_c - by, tx_c - bx)
                bvx, bvy = math.cos(ang) * 660.0, math.sin(ang) * 660.0
                owner = None
                last_touch_team = ot
                event_text = "Dégagement du gardien"
            elif local_tick <= 14 and scenario in ("Engagement", "Touche", "Coup franc") and ot == kick_team:
                cands = [k for k in range(1, 11) if k != os]
                if scenario == "Coup franc" and dist_goal < 8200.0 and rng.random() < 0.45:
                    aim_x = rng.uniform(-1050, 1050)
                    ang = math.atan2(PITCH_HALF_L * d - by, aim_x - bx)
                    bvx, bvy = math.cos(ang) * kick_pow, math.sin(ang) * kick_pow
                    owner = None
                    last_touch_team = ot
                    event_text = "Tir direct sur coup franc !"
                else:
                    tgt_tm = min(cands, key=lambda k: abs(dist2(pos[ot][k][0], pos[ot][k][1], ox, oy) - 3200 ** 2))
                    tx_c, ty_c = pos[ot][tgt_tm]
                    ang = math.atan2(ty_c - by, tx_c - bx)
                    bvx, bvy = math.cos(ang) * 520.0, math.sin(ang) * 520.0
                    owner = None
                    last_touch_team = ot
                    event_text = f"Remise en jeu ({scenario})"
            else:
                # Jeu courant : prend en compte Tir, Technique, Résistance
                stealer = min(range(1, 11), key=lambda k: dist2(pos[1 - ot][k][0], pos[1 - ot][k][1], ox, oy))
                nearest_d2 = dist2(pos[1 - ot][stealer][0], pos[1 - ot][stealer][1], ox, oy)
                # Tir si à portée
                if dist_goal < 5800.0 and rng.random() < (0.18 + 0.12 * (sp_o.kicking / 100.0)):
                    spread = GOAL_HALF_W * (1.55 - 0.40 * (sp_o.kicking / 100.0))
                    aim_x = rng.uniform(-spread, spread)
                    ang = math.atan2(PITCH_HALF_L * d - by, aim_x - bx)
                    bvx, bvy = math.cos(ang) * kick_pow, math.sin(ang) * kick_pow
                    owner = None
                    last_touch_team = ot
                    event_text = f"Tir de #{sp_o.number} ({'Bleu' if ot == 0 else 'Rouge'}) !"
                elif nearest_d2 < 650.0 ** 2:
                    # Duel physique : Résistance du défenseur vs Technique + Résistance du porteur
                    def_sp = teams[1 - ot][stealer]
                    steal_p = clamp(0.22 + 0.002 * (def_sp.toughness - (sp_o.technique + sp_o.toughness) * 0.5), 0.10, 0.40)
                    if rng.random() < steal_p:
                        owner = (1 - ot, stealer)
                        poss_team = 1 - ot
                        last_touch_team = 1 - ot
                        kick_cooldown = 8
                        event_text = f"Récupération de #{def_sp.number} ({'Bleu' if (1 - ot) == 0 else 'Rouge'})"
                elif (nearest_d2 < 1600.0 ** 2 and rng.random() < 0.22) or rng.random() < 0.09:
                    off_lim = offside_blue if ot == 0 else offside_red
                    cands = [
                        k for k in range(1, 11)
                        if k != os and pos[ot][k][1] * d <= off_lim + 200.0
                        and 1200.0 ** 2 < dist2(pos[ot][k][0], pos[ot][k][1], ox, oy) < 8500.0 ** 2
                    ]
                    if cands:
                        best_k = max(cands, key=lambda k: pos[ot][k][1] * d + rng.uniform(-1400, 1400))
                        tx_c, ty_c = pos[ot][best_k]
                        ang = math.atan2(ty_c - by, tx_c - bx)
                        pass_spd = 460.0 + 1.0 * sp_o.technique
                        bvx, bvy = math.cos(ang) * pass_spd, math.sin(ang) * pass_spd
                        owner = None
                        last_touch_team = ot
                        event_text = f"Passe de #{sp_o.number} vers #{teams[ot][best_k].number}"
        elif owner is None:
            bx += bvx
            by += bvy
            bvx *= 0.96
            bvy *= 0.96

            if abs(by) >= PITCH_HALF_L:
                is_stoppage = True
                if abs(bx) <= GOAL_HALF_W:
                    scoring_team = 0 if by > 0 else 1
                    cur_score[scoring_team] += 1
                    event_text = f"BUT POUR LES {'BLEUS' if scoring_team == 0 else 'ROUGES'} ! ({cur_score[0]} - {cur_score[1]})"
                    next_scenario = "Engagement"
                    next_kick_team = 1 - scoring_team
                    next_xy = (0.0, 0.0)
                else:
                    def_goal_team = 1 if by > 0 else 0
                    if last_touch_team == def_goal_team:
                        event_text = f"Corner pour les {'Bleus' if (1 - def_goal_team) == 0 else 'Rouges'} !"
                        next_scenario = "Corner"
                        next_kick_team = 1 - def_goal_team
                        next_xy = (7950.0 if bx >= 0 else -7950.0, PITCH_HALF_L * (1 if next_kick_team == 0 else -1))
                    else:
                        event_text = f"Sortie de but — Dégagement {'Bleu' if def_goal_team == 0 else 'Rouge'}"
                        next_scenario = "Dégagement"
                        next_kick_team = def_goal_team
                        next_xy = (0.0, -11000.0 if def_goal_team == 0 else 11000.0)
            elif abs(bx) >= PITCH_HALF_W:
                is_stoppage = True
                next_kick_team = 1 - last_touch_team
                next_scenario = "Touche"
                next_xy = (8050.0 if bx >= 0 else -8050.0, clamp(by, -10800.0, 10800.0))
                event_text = f"Touche pour les {'Bleus' if next_kick_team == 0 else 'Rouges'}"
            else:
                speed_b = math.hypot(bvx, bvy)
                for t in range(2):
                    for s in range(11):
                        px, py = pos[t][s]
                        cap_r = 520.0 if s == 0 else 420.0
                        if dist2(px, py, bx, by) <= cap_r ** 2:
                            if s == 0 and speed_b > 520.0 and rng.random() < 0.42:
                                continue
                            owner = (t, s)
                            poss_team = t
                            last_touch_team = t
                            bvx = bvy = 0.0
                            kick_cooldown = 7
                            if s == 0:
                                event_text = f"Arrêt du gardien ({'Bleu' if t == 0 else 'Rouge'}) !"
                            else:
                                event_text = f"Contrôle de #{teams[t][s].number} ({'Bleu' if t == 0 else 'Rouge'})"
                            break
                    if owner is not None:
                        break
                if owner is None and speed_b < 25.0:
                    best_p = min(
                        ((t, s) for t in range(2) for s in range(11)),
                        key=lambda ts: dist2(pos[ts[0]][ts[1]][0], pos[ts[0]][ts[1]][1], bx, by),
                    )
                    owner = best_p
                    poss_team = best_p[0]
                    last_touch_team = best_p[0]
                    kick_cooldown = 6

        frames.append(SimFrame(
            tick=tick,
            match_seconds=match_sec,
            score=(cur_score[0], cur_score[1]),
            ball_x=clamp(bx, -PITCH_HALF_W, PITCH_HALF_W),
            ball_y=clamp(by, -PITCH_HALF_L, PITCH_HALF_L),
            ball_owner=owner,
            poss_team=poss_team,
            offside_blue=offside_blue,
            event_text=event_text,
            is_stoppage=is_stoppage,
            segment_id=segment_id,
            players=frame_players,
        ))
        local_tick += 1
        if is_stoppage:
            break

    return frames, (cur_score[0], cur_score[1]), next_scenario, next_kick_team, next_xy, fat


def simulate_half(
    teams: List[List[PlayerSpec]],
    tactics: List[TeamTactics],
    second_half: bool,
    base_seed: int,
    from_segment: Optional[SegmentStart] = None,
) -> Tuple[List[SimFrame], List[SegmentStart]]:
    """Simule une mi-temps complète (45 min) en enchaînant les séquences jusqu'au coup de sifflet."""
    base_sec = 45 * 60.0 if second_half else 0.0
    if from_segment is None:
        cur_tick = 0
        cur_score = (0, 0)
        cur_scen = "Engagement"
        cur_kteam = 1 if second_half else 0
        cur_xy = (0.0, 0.0)
        cur_fat = [[0.0] * 11, [0.0] * 11]
        seg_id = 0
        rng_s = random.Random(base_seed)
    else:
        cur_tick = from_segment.start_tick
        cur_score = from_segment.score
        cur_scen = from_segment.scenario
        cur_kteam = from_segment.kick_team
        cur_xy = from_segment.restart_xy
        cur_fat = copy.deepcopy(from_segment.fatigues)
        seg_id = from_segment.segment_id
        rng_s = random.Random(from_segment.seed)

    all_frames: List[SimFrame] = []
    segments: List[SegmentStart] = []

    while cur_tick < HALF_TICKS:
        s_seed = rng_s.randint(1, 999999)
        segments.append(SegmentStart(
            segment_id=seg_id,
            start_frame_idx=len(all_frames),
            start_tick=cur_tick,
            score=cur_score,
            scenario=cur_scen,
            kick_team=cur_kteam,
            restart_xy=cur_xy,
            fatigues=copy.deepcopy(cur_fat),
            seed=s_seed,
        ))
        seg_frames, cur_score, cur_scen, cur_kteam, cur_xy, cur_fat = simulate_segment(
            teams, tactics, cur_scen, cur_kteam, cur_xy,
            cur_tick, HALF_TICKS, base_sec, cur_score, cur_fat, seg_id, s_seed,
        )
        all_frames.extend(seg_frames)
        cur_tick += len(seg_frames)
        seg_id += 1
        if not seg_frames:
            break

    if all_frames:
        last = all_frames[-1]
        last.event_text = f"Fin de la {'2e' if second_half else '1re'} mi-temps ! ({last.score[0]} - {last.score[1]})"
    return all_frames, segments


def launch_gui() -> None:
    import tkinter as tk
    from tkinter import ttk

    root = tk.Tk()
    root.title("NPFC — Simulateur 11v11 (Mi-temps & Actions)")
    root.geometry("1260x760")

    teams = build_default_teams()
    tactics = [TeamTactics(play_style=0), TeamTactics(play_style=0)]
    state = {
        "mode": "half",          # "half" (Mi-temps 45 min) ou "single" (Action unique)
        "second_half": False,    # False = 1re MT (00:00->45:00), True = 2e MT (45:00->90:00)
        "scenario": "Engagement",
        "frames": [],
        "segments": [],
        "idx": 0,
        "playing": False,
        "speed_mult": 1,
        "focus": (0, 9),         # #9 AT Bleu par défaut
        "seed": 42,
        "paused_on_stoppage": False,
    }

    # --- Bandeau supérieur : Chronomètre, Score & Possession ---
    top_bar = tk.Frame(root, bg="#0f172a", height=48)
    top_bar.pack(fill=tk.X)
    clock_lbl = tk.Label(top_bar, text="00:00", bg="#1e293b", fg="#fde047", font=("Consolas", 14, "bold"), padx=14, pady=6)
    clock_lbl.pack(side=tk.LEFT, padx=(10, 8), pady=4)
    score_lbl = tk.Label(top_bar, text="BLEU 0 - 0 ROUGE", bg="#0f172a", fg="white", font=("Segoe UI", 12, "bold"), padx=10)
    score_lbl.pack(side=tk.LEFT)
    banner_lbl = tk.Label(top_bar, text="", bg="#0f172a", fg="#93c5fd", font=("Segoe UI", 10, "bold"), padx=14)
    banner_lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)

    # --- Corps : Terrain HORIZONTAL à gauche, Panneau de contrôle à droite ---
    body = ttk.Frame(root, padding=8)
    body.pack(fill=tk.BOTH, expand=True)

    cw, ch = 760, 520
    left_col = ttk.Frame(body)
    left_col.pack(side=tk.LEFT, fill=tk.BOTH)
    canvas = tk.Canvas(left_col, width=cw, height=ch, bg="#2e7d32", highlightthickness=2, highlightbackground="#14532d")
    canvas.pack()

    # Barre d'arrêt de jeu (s'active quand "Pause aux arrêts de jeu" met en pause)
    stop_bar = ttk.Frame(left_col, padding=(0, 6, 0, 0))
    stop_bar.pack(fill=tk.X)
    stop_lbl = ttk.Label(stop_bar, text="", font=("Segoe UI", 9, "bold"), foreground="#b45309")
    stop_lbl.pack(side=tk.LEFT)
    replay_seg_btn = ttk.Button(stop_bar, text="↺ Rejouer la séquence précédente", command=lambda: replay_current_segment())
    cont_seg_btn = ttk.Button(stop_bar, text="▶ Continuer le match", command=lambda: continue_after_stoppage())
    replay_seg_btn.pack(side=tk.RIGHT, padx=4)
    cont_seg_btn.pack(side=tk.RIGHT, padx=4)
    replay_seg_btn.config(state="disabled")
    cont_seg_btn.config(state="disabled")

    right = ttk.Frame(body, padding=(12, 0, 0, 0))
    right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

    # Conversion coordonnées monde -> écran HORIZONTAL (Bleu attaque Gauche -> Droite)
    # Monde Y in [-12288, +12288] -> Écran X in [30, cw-30]
    # Monde X in [-8192, +8192]   -> Écran Y in [30, ch-30]
    def w2c(wx: float, wy: float) -> Tuple[float, float]:
        sx = 30.0 + (wy + PITCH_HALF_L) / (2 * PITCH_HALF_L) * (cw - 60.0)
        sy = 30.0 + (wx + PITCH_HALF_W) / (2 * PITCH_HALF_W) * (ch - 60.0)
        return sx, sy

    def c2w_y(sx: float) -> float:
        return clamp((sx - 30.0) / (cw - 60.0) * (2 * PITCH_HALF_L) - PITCH_HALF_L, -PITCH_HALF_L, PITCH_HALF_L)

    def get_static_zone_lines() -> Tuple[float, float, float]:
        pos_y = -6500.0 + (tactics[0].zone_pos / 100.0) * 13000.0
        half_span = 2200.0 + (tactics[0].zone_width / 100.0) * 5800.0
        return (
            clamp(pos_y - half_span, -PITCH_HALF_L + 400.0, PITCH_HALF_L - 400.0),
            clamp(pos_y, -PITCH_HALF_L + 800.0, PITCH_HALF_L - 800.0),
            clamp(pos_y + half_span, -PITCH_HALF_L + 400.0, PITCH_HALF_L - 400.0),
        )

    # --- Section 1 : Mode de simulation ---
    sec1 = ttk.LabelFrame(right, text="1. Mode de simulation", padding=8)
    sec1.pack(fill=tk.X, pady=(0, 8))

    mode_var = tk.StringVar(value="half")
    m_row = ttk.Frame(sec1)
    m_row.pack(fill=tk.X)
    ttk.Radiobutton(m_row, text="Mi-temps complète (45 min)", variable=mode_var, value="half", command=lambda: on_mode_change()).pack(side=tk.LEFT)
    ttk.Radiobutton(m_row, text="Action unique", variable=mode_var, value="single", command=lambda: on_mode_change()).pack(side=tk.LEFT, padx=10)

    # Options Mi-temps
    half_frame = ttk.Frame(sec1)
    half_frame.pack(fill=tk.X, pady=(6, 0))
    half_var = tk.IntVar(value=0)
    ttk.Radiobutton(half_frame, text="1re mi-temps (00:00→45:00)", variable=half_var, value=0, command=lambda: run_sim(False)).pack(side=tk.LEFT)
    ttk.Radiobutton(half_frame, text="2e mi-temps (45:00→90:00)", variable=half_var, value=1, command=lambda: run_sim(False)).pack(side=tk.LEFT, padx=8)

    pause_stop_var = tk.BooleanVar(value=False)  # Désactivé par défaut !
    pause_stop_chk = ttk.Checkbutton(sec1, text="Pause automatique aux arrêts de jeu (pour rejouer une séquence)", variable=pause_stop_var)
    pause_stop_chk.pack(anchor="w", pady=(4, 0))

    # Options Action unique
    single_frame = ttk.Frame(sec1)
    scen_var = tk.StringVar(value="Engagement")
    ttk.Label(single_frame, text="Situation :").pack(side=tk.LEFT)
    scen_cb = ttk.Combobox(single_frame, textvariable=scen_var, values=SCENARIOS, state="readonly", width=16)
    scen_cb.pack(side=tk.LEFT, padx=6)
    scen_cb.bind("<<ComboboxSelected>>", lambda e: run_sim(False))

    btn_row1 = ttk.Frame(sec1)
    btn_row1.pack(fill=tk.X, pady=(6, 0))
    ttk.Button(btn_row1, text="Rejouer (même tirage)", command=lambda: run_sim(False)).pack(side=tk.LEFT, padx=(0, 6))
    ttk.Button(btn_row1, text="Nouveau match / action", command=lambda: run_sim(True)).pack(side=tk.LEFT)

    def on_mode_change():
        state["mode"] = mode_var.get()
        if state["mode"] == "half":
            single_frame.pack_forget()
            half_frame.pack(fill=tk.X, pady=(6, 0), before=pause_stop_chk)
            pause_stop_chk.pack(anchor="w", pady=(4, 0), before=btn_row1)
        else:
            half_frame.pack_forget()
            pause_stop_chk.pack_forget()
            single_frame.pack(fill=tk.X, pady=(6, 0), before=btn_row1)
        run_sim(False)

    # --- Section 2 : Joueur observé (point jaune vif) ---
    sec2 = ttk.LabelFrame(right, text="2. Joueur observé (clique sur un point du terrain)", padding=8)
    sec2.pack(fill=tk.X, pady=(0, 8))

    focus_title = ttk.Label(sec2, text="", font=("Segoe UI", 10, "bold"))
    focus_title.pack(anchor="w")

    type_row = ttk.Frame(sec2)
    type_row.pack(fill=tk.X, pady=(4, 4))
    ttk.Label(type_row, text="Type :").pack(side=tk.LEFT)
    ptype_var = tk.StringVar(value="Équilibré")
    ptype_cb = ttk.Combobox(type_row, textvariable=ptype_var, values=list(TYPE_PRESETS_FR.keys()), state="readonly", width=15)
    ptype_cb.pack(side=tk.LEFT, padx=6)
    watch_var = tk.BooleanVar(value=False)
    watch_chk = ttk.Checkbutton(type_row, text="Surveillé", variable=watch_var)
    watch_chk.pack(side=tk.LEFT, padx=6)

    def reset_all_balanced():
        for t in range(2):
            for s in range(11):
                teams[t][s].ptype = "Équilibré"
                teams[t][s].watched = False
        ptype_var.set("Équilibré")
        watch_var.set(False)
        run_sim(False)

    ttk.Button(type_row, text="Tous Équilibré", command=reset_all_balanced).pack(side=tk.RIGHT)

    def on_ptype_change(*_):
        t, s = state["focus"]
        if s > 0:
            teams[t][s].ptype = ptype_var.get()
            teams[t][s].watched = watch_var.get()
            if not state["paused_on_stoppage"]:
                run_sim(False)

    ptype_cb.bind("<<ComboboxSelected>>", on_ptype_change)
    watch_chk.config(command=on_ptype_change)

    why_box = tk.Label(
        sec2, text="", justify="left", anchor="w", wraplength=430,
        bg="#f1f5f9", fg="#0f172a", font=("Segoe UI", 9), padx=8, pady=6, relief="groove",
    )
    why_box.pack(fill=tk.X, pady=(4, 0))

    # --- Section 3 : Tactique & Affichage ---
    sec3 = ttk.LabelFrame(right, text="3. Tactique (Bleu) & Affichage", padding=8)
    sec3.pack(fill=tk.X, pady=(0, 8))

    st_row = ttk.Frame(sec3)
    st_row.pack(fill=tk.X, pady=(0, 4))
    ttk.Label(st_row, text="Style :").pack(side=tk.LEFT, padx=(0, 4))
    style_var = tk.IntVar(value=0)
    for idx, lbl in enumerate(["Équilibré", "Offensif", "Défensif"]):
        ttk.Radiobutton(st_row, text=lbl, variable=style_var, value=idx, command=lambda: apply_tactics()).pack(side=tk.LEFT, padx=3)

    def add_tac_slider(label: str, init: int):
        r = ttk.Frame(sec3)
        r.pack(fill=tk.X, pady=2)
        ttk.Label(r, text=label, width=22).pack(side=tk.LEFT)
        v = tk.IntVar(value=init)
        vl = ttk.Label(r, text=str(init), width=4)
        vl.pack(side=tk.RIGHT)
        sc = ttk.Scale(r, from_=0, to=100, orient="horizontal", variable=v,
                       command=lambda val: (vl.config(text=str(int(float(val)))), preview_zone()))
        sc.pack(side=tk.RIGHT, fill=tk.X, expand=True)
        sc.bind("<ButtonRelease-1>", lambda e: apply_tactics())
        return v, vl

    zpos_var, zpos_lbl = add_tac_slider("Zone Position (orange)", 55)
    zwid_var, zwid_lbl = add_tac_slider("Limites de zone (rouge)", 50)

    def preview_zone():
        tactics[0].zone_pos = int(zpos_var.get())
        tactics[0].zone_width = int(zwid_var.get())
        redraw()

    def apply_tactics():
        tactics[0].play_style = style_var.get()
        tactics[0].zone_pos = int(zpos_var.get())
        tactics[0].zone_width = int(zwid_var.get())
        if not state["paused_on_stoppage"]:
            run_sim(False)

    opt1 = ttk.Frame(sec3)
    opt1.pack(fill=tk.X, pady=(4, 2))
    hide_num_var = tk.BooleanVar(value=False)
    zone_chk_var = tk.BooleanVar(value=True)
    heat_chk_var = tk.BooleanVar(value=True)
    trail_chk_var = tk.BooleanVar(value=False)
    ttk.Checkbutton(opt1, text="Masquer les numéros", variable=hide_num_var, command=lambda: redraw()).pack(side=tk.LEFT)
    ttk.Checkbutton(opt1, text="Zone fixe", variable=zone_chk_var, command=lambda: redraw()).pack(side=tk.LEFT, padx=10)
    opt2 = ttk.Frame(sec3)
    opt2.pack(fill=tk.X)
    ttk.Checkbutton(opt2, text="Carte de chaleur (carrés jaunes)", variable=heat_chk_var, command=lambda: redraw()).pack(side=tk.LEFT)
    ttk.Checkbutton(opt2, text="Ligne trajectoire", variable=trail_chk_var, command=lambda: redraw()).pack(side=tk.LEFT, padx=8)

    ttk.Label(
        right,
        text="Stats : tous les joueurs sont en S (énergie 100 % au départ).\n"
             "Point JAUNE = joueur observé • Bleus = Ton équipe (→) • Rouges = Adversaire (←)\n"
             "Glisse les lignes orange/rouges sur le terrain pour régler la zone.",
        font=("Segoe UI", 8), foreground="#475569", justify="left",
    ).pack(anchor="w", pady=(4, 0))

    # --- Barre de Timeline en bas ---
    tl_frame = ttk.Frame(root, padding=(10, 4, 10, 10))
    tl_frame.pack(fill=tk.X, side=tk.BOTTOM)

    play_btn = ttk.Button(tl_frame, text="▶ Lecture", width=11, command=lambda: toggle_play())
    ttk.Button(tl_frame, text="⏮", width=3, command=lambda: seek(0)).pack(side=tk.LEFT, padx=2)
    ttk.Button(tl_frame, text="◀ -1", width=5, command=lambda: seek(state["idx"] - 1)).pack(side=tk.LEFT, padx=2)
    play_btn.pack(side=tk.LEFT, padx=4)
    ttk.Button(tl_frame, text="+1 ▶", width=5, command=lambda: seek(state["idx"] + 1)).pack(side=tk.LEFT, padx=2)
    ttk.Button(tl_frame, text="⏭", width=3, command=lambda: seek(len(state["frames"]) - 1)).pack(side=tk.LEFT, padx=2)

    spd_var = tk.IntVar(value=1)
    for m in (1, 2, 4):
        ttk.Radiobutton(tl_frame, text=f"×{m}", variable=spd_var, value=m).pack(side=tk.LEFT, padx=2)

    tl_var = tk.IntVar(value=0)
    tl_scale = ttk.Scale(tl_frame, from_=0, to=1, orient="horizontal", variable=tl_var)
    tl_scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10)

    def on_scrub(val):
        if state["frames"]:
            state["idx"] = int(clamp(round(float(val)), 0, len(state["frames"]) - 1))
            redraw()

    tl_scale.config(command=on_scrub)

    def clear_stoppage_ui():
        state["paused_on_stoppage"] = False
        stop_lbl.config(text="")
        replay_seg_btn.config(state="disabled")
        cont_seg_btn.config(state="disabled")

    def seek(new_idx: int):
        if not state["frames"]:
            return
        state["playing"] = False
        clear_stoppage_ui()
        play_btn.config(text="▶ Lecture")
        state["idx"] = int(clamp(new_idx, 0, len(state["frames"]) - 1))
        tl_var.set(state["idx"])
        redraw()

    def toggle_play():
        if not state["frames"]:
            return
        if state["idx"] >= len(state["frames"]) - 1:
            state["idx"] = 0
        clear_stoppage_ui()
        state["playing"] = not state["playing"]
        play_btn.config(text="⏸ Pause" if state["playing"] else "▶ Lecture")

    def continue_after_stoppage():
        clear_stoppage_ui()
        if state["idx"] < len(state["frames"]) - 1:
            state["idx"] += 1
            tl_var.set(state["idx"])
            state["playing"] = True
            play_btn.config(text="⏸ Pause")
            redraw()

    def replay_current_segment():
        """Rejoue uniquement la séquence qui vient de se terminer (avec un nouveau tirage) et recalcule la suite du match."""
        if state["mode"] != "half" or not state["frames"] or not state["segments"]:
            return
        cur_seg_id = state["frames"][state["idx"]].segment_id
        seg_pos = next((i for i, sg in enumerate(state["segments"]) if sg.segment_id == cur_seg_id), None)
        if seg_pos is None:
            return
        seg = copy.deepcopy(state["segments"][seg_pos])
        seg.seed = random.randint(1, 999999)
        prefix_frames = state["frames"][: seg.start_frame_idx]
        prefix_segs = state["segments"][: seg_pos]

        new_tail_frames, new_tail_segs = simulate_half(
            teams, tactics, second_half=(half_var.get() == 1),
            base_seed=state["seed"], from_segment=seg,
        )
        # Réajuster start_frame_idx des nouveaux segments
        offset = len(prefix_frames)
        for sg in new_tail_segs:
            sg.start_frame_idx += offset

        state["frames"] = prefix_frames + new_tail_frames
        state["segments"] = prefix_segs + new_tail_segs
        tl_scale.config(from_=0, to=max(1, len(state["frames"]) - 1))
        state["idx"] = seg.start_frame_idx
        tl_var.set(state["idx"])
        clear_stoppage_ui()
        state["playing"] = True
        play_btn.config(text="⏸ Pause")
        redraw()

    # Interactions souris sur le terrain horizontal
    drag_mode = {"kind": None}

    def on_canvas_press(ev):
        if not state["frames"]:
            return
        if zone_chk_var.get():
            zb, zp, zt = get_static_zone_lines()
            sx_b, _ = w2c(0, zb)
            sx_p, _ = w2c(0, zp)
            sx_t, _ = w2c(0, zt)
            if abs(ev.x - sx_p) <= 9:
                drag_mode["kind"] = "zone_pos"
                return
            if abs(ev.x - sx_b) <= 9 or abs(ev.x - sx_t) <= 9:
                drag_mode["kind"] = "zone_lim"
                return

        fr = state["frames"][state["idx"]]
        best, best_d = None, 22.0
        for t in range(2):
            for s in range(11):
                pf = fr.players[t][s]
                px, py = w2c(pf.x, pf.y)
                d = math.hypot(ev.x - px, ev.y - py)
                if d < best_d:
                    best_d, best = d, (t, s)
        if best is not None:
            state["focus"] = best
            sync_focus_controls()
            redraw()

    def on_canvas_drag(ev):
        if not drag_mode["kind"]:
            return
        wy = c2w_y(ev.x)
        if drag_mode["kind"] == "zone_pos":
            np = int(clamp(round((wy + 6500.0) / 13000.0 * 100.0), 0, 100))
            tactics[0].zone_pos = np
            zpos_var.set(np)
            zpos_lbl.config(text=str(np))
        elif drag_mode["kind"] == "zone_lim":
            _, zp, _ = get_static_zone_lines()
            nw = int(clamp(round((abs(wy - zp) - 2200.0) / 5800.0 * 100.0), 0, 100))
            tactics[0].zone_width = nw
            zwid_var.set(nw)
            zwid_lbl.config(text=str(nw))
        redraw()

    def on_canvas_release(ev):
        if drag_mode["kind"]:
            drag_mode["kind"] = None
            apply_tactics()

    canvas.bind("<ButtonPress-1>", on_canvas_press)
    canvas.bind("<B1-Motion>", on_canvas_drag)
    canvas.bind("<ButtonRelease-1>", on_canvas_release)

    def sync_focus_controls():
        t, s = state["focus"]
        sp = teams[t][s]
        eq = "Ton équipe (Bleu)" if t == 0 else "Adversaire (Rouge)"
        focus_title.config(text=f"#{sp.number} ({sp.pos}) — {eq}  [Toutes stats : S]")
        ptype_var.set(sp.ptype)
        watch_var.set(sp.watched)
        ptype_cb.config(state="disabled" if s == 0 else "readonly")
        watch_chk.config(state="disabled" if s == 0 else "normal")

    def run_sim(new_seed: bool):
        clear_stoppage_ui()
        if new_seed:
            state["seed"] = random.randint(1, 99999)
        state["second_half"] = (half_var.get() == 1)
        state["scenario"] = scen_var.get()
        if state["mode"] == "half":
            frames, segs = simulate_half(teams, tactics, state["second_half"], state["seed"])
            state["frames"], state["segments"] = frames, segs
        else:
            sc = state["scenario"]
            rxy = (0.0, 0.0)
            if sc == "Corner":
                rxy = (7950.0, 12050.0)
            elif sc == "Coup franc":
                rxy = (-2200.0, 5600.0)
            elif sc == "Touche":
                rxy = (-8050.0, 1800.0)
            elif sc == "Dégagement":
                rxy = (0.0, -11000.0)
            frames, *_ = simulate_segment(
                teams, tactics, sc, 0, rxy, 0, 1500, 0.0, (0, 0), [[0.0] * 11, [0.0] * 11], 0, state["seed"],
            )
            state["frames"], state["segments"] = frames, []
        state["idx"] = 0
        state["playing"] = True
        play_btn.config(text="⏸ Pause")
        tl_scale.config(from_=0, to=max(1, len(state["frames"]) - 1))
        tl_var.set(0)
        sync_focus_controls()
        redraw()

    def redraw():
        if not state["frames"]:
            return
        fr: SimFrame = state["frames"][state["idx"]]
        canvas.delete("all")

        # Terrain horizontal
        x0, y0 = w2c(-PITCH_HALF_W, -PITCH_HALF_L)
        x1, y1 = w2c(PITCH_HALF_W, PITCH_HALF_L)
        # Bandes d'herbe subtiles
        for i in range(12):
            bx0 = x0 + i * (x1 - x0) / 12.0
            bx1 = x0 + (i + 1) * (x1 - x0) / 12.0
            if i % 2 == 0:
                canvas.create_rectangle(bx0, y0, bx1, y1, fill="#338a37", outline="")
        canvas.create_rectangle(x0, y0, x1, y1, outline="white", width=2)
        mx, _ = w2c(0, 0)
        canvas.create_line(mx, y0, mx, y1, fill="white", width=2)
        cx0, cy0 = w2c(0, 0)
        canvas.create_oval(cx0 - 44, cy0 - 44, cx0 + 44, cy0 + 44, outline="white", width=2)
        # Surfaces de réparation & buts (Gauche = Bleu, Droite = Rouge)
        for sgn in (-1, 1):
            px0, py0 = w2c(-4000, sgn * PITCH_HALF_L)
            px1, py1 = w2c(4000, sgn * (PITCH_HALF_L - 3600))
            canvas.create_rectangle(min(px0, px1), py0, max(px0, px1), py1, outline="white", width=2)
            gx, gy0 = w2c(-GOAL_HALF_W, sgn * PITCH_HALF_L)
            _, gy1 = w2c(GOAL_HALF_W, sgn * PITCH_HALF_L)
            canvas.create_line(gx, gy0, gx, gy1, fill="#fde047", width=4)

        ft, fs = state["focus"]
        f_pf = fr.players[ft][fs]

        # Carte de chaleur (carrés jaunes comme dans le jeu !) du joueur observé jusqu'à l'instant actuel
        if heat_chk_var.get():
            visited = set()
            step_x = (x1 - x0) / 24.0
            step_y = (y1 - y0) / 16.0
            for f in state["frames"][: state["idx"] + 1]:
                p = f.players[ft][fs]
                sx, sy = w2c(p.x, p.y)
                gx_i = int(clamp((sx - x0) // step_x, 0, 23))
                gy_i = int(clamp((sy - y0) // step_y, 0, 15))
                visited.add((gx_i, gy_i))
            for gx_i, gy_i in visited:
                rx0 = x0 + gx_i * step_x + 2
                ry0 = y0 + gy_i * step_y + 2
                canvas.create_rectangle(rx0, ry0, rx0 + step_x - 4, ry0 + step_y - 4, fill="#facc15", stipple="gray50", outline="")

        # Zone privilégiée FIXE (lignes VERTICALES orange + rouges)
        if zone_chk_var.get():
            zb, zp, zt = get_static_zone_lines()
            sx_b, _ = w2c(0, zb)
            sx_p, _ = w2c(0, zp)
            sx_t, _ = w2c(0, zt)
            canvas.create_rectangle(sx_b, y0, sx_t, y1, fill="#f43f5e", stipple="gray12", outline="")
            canvas.create_line(sx_b, y0, sx_b, y1, fill="#ef4444", width=2)
            canvas.create_line(sx_t, y0, sx_t, y1, fill="#ef4444", width=2)
            canvas.create_line(sx_p, y0, sx_p, y1, fill="#f97316", width=3)

        # Ligne de hors-jeu
        off_sx, _ = w2c(0, fr.offside_blue)
        canvas.create_line(off_sx, y0, off_sx, y1, fill="#bae6fd", width=1, dash=(5, 4))

        # Trajectoire optionnelle du joueur observé
        if trail_chk_var.get():
            past = [w2c(f.players[ft][fs].x, f.players[ft][fs].y) for f in state["frames"][max(0, state["idx"] - 180) : state["idx"] + 1]]
            if len(past) >= 2:
                canvas.create_line(*[c for p in past for c in p], fill="#fde047", width=2)

        # Flèche cible du joueur observé
        pcx, pcy = w2c(f_pf.x, f_pf.y)
        tcx, tcy = w2c(f_pf.tx, f_pf.ty)
        if math.hypot(tcx - pcx, tcy - pcy) > 10:
            canvas.create_line(pcx, pcy, tcx, tcy, fill="#fef08a", width=2, arrow=tk.LAST)

        # Les 22 joueurs (PAS de cercle blanc autour du porteur ; joueur observé = couleur JAUNE VIF)
        hide_nums = hide_num_var.get()
        for t in range(2):
            for s in range(11):
                pf = fr.players[t][s]
                sp = teams[t][s]
                px, py = w2c(pf.x, pf.y)
                is_focus = (t, s) == (ft, fs)
                if is_focus:
                    fill_c, out_c, txt_c = "#facc15", "#0f172a", "#0f172a"
                    r = 10
                elif s == 0:
                    fill_c, out_c, txt_c = ("#cbd5e1" if t == 0 else "#f97316"), "#0f172a", "#0f172a"
                    r = 8
                elif t == 0:
                    fill_c, out_c, txt_c = "#2563eb", "white", "white"
                    r = 8
                else:
                    fill_c, out_c, txt_c = "#dc2626", "white", "white"
                    r = 8
                canvas.create_oval(px - r, py - r, px + r, py + r, fill=fill_c, outline=out_c, width=1.8)
                if not hide_nums:
                    canvas.create_text(px, py, text=str(sp.number), fill=txt_c, font=("Segoe UI", 7, "bold"))

        # Ballon
        bcx, bcy = w2c(fr.ball_x, fr.ball_y)
        canvas.create_oval(bcx - 5, bcy - 5, bcx + 5, bcy + 5, fill="white", outline="black", width=1.5)

        # Bandeau supérieur : Chronomètre, Score, Possession
        mins = int(fr.match_seconds // 60)
        secs = int(fr.match_seconds % 60)
        clock_lbl.config(text=f"{mins:02d}:{secs:02d}")
        score_lbl.config(text=f"BLEU {fr.score[0]} - {fr.score[1]} ROUGE")
        if fr.ball_owner is not None:
            ot, os = fr.ball_owner
            who = f"BLEU #{teams[ot][os].number}" if ot == 0 else f"ROUGE #{teams[ot][os].number}"
            banner_lbl.config(text=f"Possession : {who}   |   {fr.event_text}", fg="#93c5fd" if ot == 0 else "#fca5a5")
        else:
            banner_lbl.config(text=f"Ballon libre   |   {fr.event_text}", fg="#fde047")

        # Encadré du joueur observé (inclut son énergie !)
        sp = teams[ft][fs]
        if fr.ball_owner == (ft, fs):
            statut = "Il A le ballon."
        elif fr.poss_team == ft:
            statut = "Son équipe a le ballon (attaque, sans ballon)."
        else:
            statut = "L'adversaire a le ballon (défense)."
        why_box.config(
            text=f"Statut : {statut}\n"
                 f"Type : {sp.ptype}   |   Énergie : {f_pf.energy_pct} %" + ("  [Surveillé]" if sp.watched else "") + "\n"
                 f"Action : {f_pf.action_text}"
        )

    def loop():
        if state["playing"] and state["frames"]:
            step = spd_var.get()
            stopped = False
            for _ in range(step):
                if state["idx"] < len(state["frames"]) - 1:
                    state["idx"] += 1
                    fr = state["frames"][state["idx"]]
                    if state["mode"] == "half" and pause_stop_var.get() and fr.is_stoppage and state["idx"] < len(state["frames"]) - 1:
                        state["playing"] = False
                        state["paused_on_stoppage"] = True
                        play_btn.config(text="▶ Lecture")
                        stop_lbl.config(text=f"Arrêt de jeu : {fr.event_text}")
                        replay_seg_btn.config(state="normal")
                        cont_seg_btn.config(state="normal")
                        stopped = True
                        break
                else:
                    state["playing"] = False
                    play_btn.config(text="▶ Lecture")
                    break
            tl_var.set(state["idx"])
            redraw()
        root.after(60, loop)

    run_sim(new_seed=False)
    root.after(60, loop)
    root.mainloop()


def main():
    parser = argparse.ArgumentParser(description="NPFC — Simulateur 11v11 (Mi-temps & Actions)")
    parser.add_argument("--cli", action="store_true", help="Teste une 1re et une 2e mi-temps en ligne de commande")
    args = parser.parse_args()

    if args.cli:
        teams = build_default_teams()
        tactics = [TeamTactics(play_style=1), TeamTactics(play_style=0)]
        for sh in (False, True):
            frames, segs = simulate_half(teams, tactics, second_half=sh, base_seed=42)
            last = frames[-1]
            e9 = last.players[0][9].energy_pct
            lbl = "2e mi-temps (45->90)" if sh else "1re mi-temps (00->45)"
            print(f"{lbl}: {len(frames)} frames, {len(segs)} séquences | Score {last.score[0]}-{last.score[1]} | Énergie fin #9={e9}%")
    else:
        launch_gui()


if __name__ == "__main__":
    main()
