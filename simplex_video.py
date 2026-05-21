from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Sequence
from manim import *


config.background_color = "#F7F4EF"
config.frame_rate = 60


NAVY = "#16324F"
BLUE = "#1F6FEB"
TEAL = "#0E9384"
GOLD = "#D9A404"
CORAL = "#E85D5D"
SLATE = "#44546A"
INK = "#1E2430"
SOFT = "#E8EDF3"
SUCCESS = "#2B9348"


@dataclass(frozen=True)
class TableauState:
    title: str
    headers: Sequence[str]
    rows: Sequence[Sequence[str]]
    entering_col: int | None = None
    leaving_row: int | None = None
    pivot_cell: tuple[int, int] | None = None


class SimplexTheme:
    title_font_size = 34
    subtitle_font_size = 22
    body_font_size = 20
    small_font_size = 17
    equation_font_size = 30


class SimplexBaseScene(Scene):
    def make_title(self, title: str, subtitle: str | None = None) -> VGroup:
        title_mob = Text(
            title,
            font_size=SimplexTheme.title_font_size,
            color=NAVY,
            weight=BOLD,
        )
        title_mob.to_edge(UP, buff=0.4)
        if subtitle is None:
            return VGroup(title_mob)

        subtitle_mob = Text(
            subtitle,
            font_size=SimplexTheme.subtitle_font_size,
            color=SLATE,
        )
        subtitle_mob.next_to(title_mob, DOWN, buff=0.18)
        return VGroup(title_mob, subtitle_mob)

    def make_panel(self, width: float, height: float) -> RoundedRectangle:
        panel = RoundedRectangle(
            corner_radius=0.18,
            width=width,
            height=height,
            stroke_color=SOFT,
            stroke_width=2,
            fill_color=WHITE,
            fill_opacity=0.96,
        )
        panel.set_sheen(-0.1, DOWN)
        return panel

    def make_bullets(
        self,
        items: Iterable[str],
        font_size: int = SimplexTheme.body_font_size,
        color: str = INK,
        width: float = 11.0,
    ) -> VGroup:
        bullet_group = VGroup()
        for item in items:
            dot = Dot(radius=0.06, color=BLUE)
            text = Paragraph(
                item,
                font_size=font_size,
                color=color,
                line_spacing=0.85,
                alignment="left",
            )
            text.set_width(width)
            row = VGroup(dot, text).arrange(RIGHT, aligned_edge=UP, buff=0.22)
            bullet_group.add(row)
        bullet_group.arrange(DOWN, aligned_edge=LEFT, buff=0.24)
        return bullet_group

    def make_equation_card(self, *lines: str, color: str = INK) -> VGroup:
        equations = VGroup(
            *[
                MathTex(line, font_size=SimplexTheme.equation_font_size, color=color)
                for line in lines
            ]
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        card = self.make_panel(
            width=max(6.8, equations.width + 0.8),
            height=equations.height + 0.7,
        )
        equations.move_to(card.get_center())
        return VGroup(card, equations)

    def make_step_badge(self, text: str) -> VGroup:
        pill = RoundedRectangle(
            corner_radius=0.28,
            width=2.6,
            height=0.56,
            fill_color=BLUE,
            fill_opacity=1,
            stroke_width=0,
        )
        label = Text(text, color=WHITE, font_size=20, weight=BOLD)
        label.move_to(pill.get_center())
        return VGroup(pill, label)

    def make_tableau(self, state: TableauState) -> MobjectTable:
        data = [[MathTex(cell, color=INK, font_size=22) for cell in row] for row in state.rows]
        col_labels = [
            Text(label, color=NAVY, font_size=19, weight=BOLD) for label in state.headers
        ]

        table = MobjectTable(
            data,
            col_labels=col_labels,
            include_outer_lines=True,
            line_config={"stroke_color": SOFT, "stroke_width": 2},
        )
        table.scale(0.78)
        return table

    def highlight_tableau_state(
        self,
        table: MobjectTable,
        state: TableauState,
    ) -> list[Animation]:
        animations: list[Animation] = []

        if state.entering_col is not None:
            animations.append(table.get_columns()[state.entering_col].animate.set_color(BLUE))
        if state.leaving_row is not None:
            animations.append(table.get_rows()[state.leaving_row].animate.set_color(CORAL))
        if state.pivot_cell is not None:
            row_idx, col_idx = state.pivot_cell
            pivot_cell = table.get_entries((row_idx, col_idx))
            pivot_box = SurroundingRectangle(
                pivot_cell,
                color=GOLD,
                stroke_width=4,
                corner_radius=0.08,
                buff=0.08,
            )
            animations.append(Create(pivot_box))
        return animations


class SimplexIntroScene(SimplexBaseScene):
    def construct(self) -> None:
        title = self.make_title(
            "Methode du simplexe",
            "Une explication visuelle, progressive et accessible aux debutants",
        )
        self.play(FadeIn(title, shift=DOWN * 0.2))

        panel = self.make_panel(12.2, 4.8)
        panel.move_to(DOWN * 0.55)
        bullets = self.make_bullets(
            [
                "Le simplexe sert a resoudre un probleme d'optimisation lineaire.",
                "On part d'une solution de base realisable, puis on avance vers une meilleure solution.",
                "A chaque etape, on ameliore la valeur de la fonction objectif sans violer les contraintes.",
            ],
            font_size=22,
            width=10.3,
        )
        bullets.move_to(panel.get_center()).shift(UP * 0.12)

        badge = self.make_step_badge("Vue d'ensemble")
        badge.next_to(panel, UP, buff=0.2).align_to(panel, LEFT)

        self.play(FadeIn(panel), FadeIn(badge, shift=RIGHT * 0.2))
        self.play(LaggedStart(*[FadeIn(item, shift=RIGHT * 0.15) for item in bullets], lag_ratio=0.15))
        self.wait(1.5)


class SimplexWhyScene(SimplexBaseScene):
    def construct(self) -> None:
        title = self.make_title(
            "Que cherche le simplexe ?",
            "Transformer une solution faisable en une solution meilleure",
        )
        self.play(FadeIn(title, shift=DOWN * 0.2))

        left_panel = self.make_panel(5.9, 4.7).shift(LEFT * 3.3 + DOWN * 0.55)
        right_panel = self.make_panel(5.9, 4.7).shift(RIGHT * 3.3 + DOWN * 0.55)

        left_label = Text("Idee intuitive", font_size=24, color=TEAL, weight=BOLD)
        left_label.next_to(left_panel.get_top(), DOWN, buff=0.28)
        left_bullets = self.make_bullets(
            [
                "Chaque sommet du domaine realisable correspond a une solution de base.",
                "Le simplexe se deplace de sommet en sommet.",
                "Il garde uniquement les deplacements qui ameliorent la fonction objectif.",
            ],
            font_size=19,
            width=4.8,
        )
        left_bullets.next_to(left_label, DOWN, buff=0.28).align_to(left_label, LEFT)

        axes = Axes(
            x_range=[0, 6, 1],
            y_range=[0, 5, 1],
            x_length=4.0,
            y_length=3.2,
            axis_config={"color": SLATE, "include_numbers": False},
            tips=False,
        )
        axes.next_to(left_bullets, DOWN, buff=0.18)
        polygon = Polygon(
            axes.c2p(0, 0),
            axes.c2p(0, 4),
            axes.c2p(2, 4),
            axes.c2p(4, 2),
            axes.c2p(5, 0),
            color=TEAL,
            fill_color="#CDEFEA",
            fill_opacity=0.7,
            stroke_width=3,
        )
        points = VGroup(
            *[
                Dot(axes.c2p(*pt), radius=0.06, color=NAVY)
                for pt in [(0, 0), (0, 4), (2, 4), (4, 2), (5, 0)]
            ]
        )

        right_label = Text("Plan de la video", font_size=24, color=BLUE, weight=BOLD)
        right_label.next_to(right_panel.get_top(), DOWN, buff=0.28)
        right_bullets = self.make_bullets(
            [
                "Mettre le probleme en forme standard.",
                "Construire le premier tableau.",
                "Choisir la variable entrante puis la variable sortante.",
                "Pivoter pour obtenir un nouveau tableau.",
                "Repeter jusqu'a l'optimum.",
            ],
            font_size=19,
            width=4.9,
        )
        right_bullets.next_to(right_label, DOWN, buff=0.28).align_to(right_label, LEFT)

        self.play(FadeIn(left_panel), FadeIn(right_panel))
        self.play(FadeIn(left_label), FadeIn(right_label))
        self.play(
            LaggedStart(
                FadeIn(left_bullets, shift=UP * 0.15),
                Create(axes),
                DrawBorderThenFill(polygon),
                FadeIn(points),
                FadeIn(right_bullets, shift=UP * 0.15),
                lag_ratio=0.12,
            )
        )

        path = VMobject(color=GOLD, stroke_width=5)
        path.set_points_as_corners([axes.c2p(0, 0), axes.c2p(5, 0), axes.c2p(4, 2), axes.c2p(2, 4)])
        self.play(Create(path), run_time=2)
        self.wait(1.3)


class StandardFormScene(SimplexBaseScene):
    def construct(self) -> None:
        title = self.make_title(
            "Etape 1 : ecrire le probleme en forme standard",
            "On transforme les inegalites en egalites grace aux variables d'ecart",
        )
        self.play(FadeIn(title))

        left = self.make_equation_card(
            r"\max Z = 3x_1 + 5x_2",
            r"2x_1 + x_2 \leq 18",
            r"2x_1 + 3x_2 \leq 42",
            r"3x_1 + x_2 \leq 24",
            color=INK,
        )
        left.shift(LEFT * 3.5 + DOWN * 0.55)

        arrow = Arrow(LEFT, RIGHT, color=BLUE, stroke_width=5).scale(0.9)
        arrow.move_to(DOWN * 0.45)

        right = self.make_equation_card(
            r"\max Z = 3x_1 + 5x_2 + 0s_1 + 0s_2 + 0s_3",
            r"2x_1 + x_2 + s_1 = 18",
            r"2x_1 + 3x_2 + s_2 = 42",
            r"3x_1 + x_2 + s_3 = 24",
            r"x_1, x_2, s_1, s_2, s_3 \geq 0",
            color=INK,
        )
        right.shift(RIGHT * 3.4 + DOWN * 0.55)

        footer = self.make_bullets(
            [
                "Les variables d'ecart s1, s2 et s3 mesurent la ressource non utilisee.",
                "La base initiale naturelle est souvent formee par les variables d'ecart.",
            ],
            font_size=19,
            width=11.4,
        )
        footer.to_edge(DOWN, buff=0.55)

        self.play(FadeIn(left, shift=RIGHT * 0.15))
        self.play(GrowArrow(arrow))
        self.play(FadeIn(right, shift=LEFT * 0.15))
        self.play(FadeIn(footer, shift=UP * 0.15))
        self.wait(1.5)


class FirstTableauScene(SimplexBaseScene):
    def construct(self) -> None:
        title = self.make_title(
            "Etape 2 : construire le premier tableau",
            "La base initiale contient les variables d'ecart",
        )
        self.play(FadeIn(title))

        state = TableauState(
            title="Tableau initial",
            headers=["Base", "x1", "x2", "s1", "s2", "s3", "b"],
            rows=[
                ["s_1", "2", "1", "1", "0", "0", "18"],
                ["s_2", "2", "3", "0", "1", "0", "42"],
                ["s_3", "3", "1", "0", "0", "1", "24"],
                ["Z", "-3", "-5", "0", "0", "0", "0"],
            ],
        )

        table = self.make_tableau(state)
        table.move_to(DOWN * 0.45)

        note = self.make_bullets(
            [
                "La derniere ligne represente l'objectif sous forme tableau.",
                "Une valeur negative dans la ligne de Z indique qu'on peut encore ameliorer la solution.",
            ],
            font_size=18,
            width=10.8,
        )
        note.to_edge(DOWN, buff=0.3)

        banner = self.make_step_badge("Tableau 0")
        banner.next_to(table, UP, buff=0.22).align_to(table, LEFT)

        self.play(FadeIn(table, shift=UP * 0.15), FadeIn(banner))
        self.play(FadeIn(note, shift=UP * 0.12))
        self.wait(1.5)


class PivotChoiceScene(SimplexBaseScene):
    def construct(self) -> None:
        title = self.make_title(
            "Etapes 3 et 4 : choisir la variable entrante et sortante",
            "On entre par la meilleure amelioration, puis on sort avec le test des rapports",
        )
        self.play(FadeIn(title))

        state = TableauState(
            title="Choix du pivot",
            headers=["Base", "x1", "x2", "s1", "s2", "s3", "b"],
            rows=[
                ["s_1", "2", "1", "1", "0", "0", "18"],
                ["s_2", "2", "3", "0", "1", "0", "42"],
                ["s_3", "3", "1", "0", "0", "1", "24"],
                ["Z", "-3", "-5", "0", "0", "0", "0"],
            ],
            entering_col=2,
            leaving_row=2,
            pivot_cell=(2, 2),
        )

        table = self.make_tableau(state)
        table.shift(LEFT * 2.9 + DOWN * 0.55)

        ratio_title = Text("Test des rapports sur la colonne x2", font_size=22, color=TEAL, weight=BOLD)
        ratio_title.shift(RIGHT * 3.35 + UP * 1.45)
        ratios = VGroup(
            MathTex(r"18 / 1 = 18", font_size=28, color=INK),
            MathTex(r"42 / 3 = 14", font_size=28, color=INK),
            MathTex(r"24 / 1 = 24", font_size=28, color=INK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        ratios.next_to(ratio_title, DOWN, buff=0.35).align_to(ratio_title, LEFT)

        conclusion = self.make_bullets(
            [
                "La colonne x2 entre dans la base car son coefficient dans Z est le plus negatif.",
                "Le plus petit rapport positif est 14, donc la ligne 2 sort de la base.",
                "Le pivot est l'element situe a l'intersection : 3.",
            ],
            font_size=18,
            width=5.1,
        )
        conclusion.next_to(ratios, DOWN, buff=0.42).align_to(ratio_title, LEFT)

        self.play(FadeIn(table, shift=UP * 0.15))
        self.play(*self.highlight_tableau_state(table, state))
        self.play(FadeIn(ratio_title, shift=UP * 0.15))
        self.play(LaggedStart(*[FadeIn(item, shift=RIGHT * 0.12) for item in ratios], lag_ratio=0.16))
        self.play(FadeIn(conclusion, shift=UP * 0.12))
        self.wait(1.7)


class RowOperationsScene(SimplexBaseScene):
    def construct(self) -> None:
        title = self.make_title(
            "Etapes 5 a 7 : pivoter pour creer un nouveau tableau",
            "On normalise la ligne du pivot puis on annule le reste de la colonne",
        )
        self.play(FadeIn(title))

        before_state = TableauState(
            title="Avant pivot",
            headers=["Base", "x1", "x2", "s1", "s2", "s3", "b"],
            rows=[
                ["s_1", "2", "1", "1", "0", "0", "18"],
                ["s_2", "2", "3", "0", "1", "0", "42"],
                ["s_3", "3", "1", "0", "0", "1", "24"],
                ["Z", "-3", "-5", "0", "0", "0", "0"],
            ],
        )
        after_state = TableauState(
            title="Apres pivot",
            headers=["Base", "x1", "x2", "s1", "s2", "s3", "b"],
            rows=[
                ["s_1", r"4/3", "0", "1", r"-1/3", "0", "4"],
                ["x_2", r"2/3", "1", "0", r"1/3", "0", "14"],
                ["s_3", r"7/3", "0", "0", r"-1/3", "1", "10"],
                ["Z", r"1/3", "0", "0", r"5/3", "0", "70"],
            ],
        )

        left_table = self.make_tableau(before_state)
        left_table.shift(LEFT * 3.25 + DOWN * 0.55)
        right_table = self.make_tableau(after_state)
        right_table.shift(RIGHT * 3.2 + DOWN * 0.55)

        operations = VGroup(
            MathTex(r"L_2 \leftarrow L_2 / 3", font_size=28, color=BLUE),
            MathTex(r"L_1 \leftarrow L_1 - 1L_2", font_size=28, color=INK),
            MathTex(r"L_3 \leftarrow L_3 - 1L_2", font_size=28, color=INK),
            MathTex(r"L_Z \leftarrow L_Z + 5L_2", font_size=28, color=INK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        operations.to_edge(DOWN, buff=0.28)

        arrow = Arrow(LEFT, RIGHT, color=GOLD, stroke_width=5).scale(1.15)
        arrow.move_to(DOWN * 0.4)

        self.play(FadeIn(left_table, shift=UP * 0.15))
        self.play(FadeIn(operations, shift=UP * 0.15))
        self.play(GrowArrow(arrow))
        self.play(FadeIn(right_table, shift=UP * 0.15))
        self.wait(1.8)


class OptimalityScene(SimplexBaseScene):
    def construct(self) -> None:
        title = self.make_title(
            "Etape 8 : tester l'optimalite",
            "Si aucun coefficient negatif ne reste dans la ligne de Z, on a trouve l'optimum",
        )
        self.play(FadeIn(title))

        table_state = TableauState(
            title="Tableau optimal",
            headers=["Base", "x1", "x2", "s1", "s2", "s3", "b"],
            rows=[
                ["s_1", r"0", "0", "1", r"-3/7", r"-4/7", r"0"],
                ["x_2", r"0", "1", "0", r"1/7", r"-2/7", r"12"],
                ["x_1", r"1", "0", "0", r"-1/7", r"3/7", r"4"],
                ["Z", r"0", "0", "0", r"12/7", r"1/7", r"72"],
            ],
        )

        table = self.make_tableau(table_state)
        table.shift(LEFT * 2.7 + DOWN * 0.5)

        result_panel = self.make_panel(5.2, 4.0)
        result_panel.shift(RIGHT * 3.6 + DOWN * 0.35)
        result_title = Text("Lecture de la solution", font_size=24, color=SUCCESS, weight=BOLD)
        result_title.next_to(result_panel.get_top(), DOWN, buff=0.25)
        result_lines = VGroup(
            MathTex(r"x_1 = 4", font_size=30, color=INK),
            MathTex(r"x_2 = 12", font_size=30, color=INK),
            MathTex(r"Z_{\max} = 72", font_size=30, color=SUCCESS),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        result_lines.next_to(result_title, DOWN, buff=0.35).align_to(result_title, LEFT)

        explanation = self.make_bullets(
            [
                "Les colonnes de base correspondent aux variables actives dans la solution finale.",
                "La colonne b donne directement leurs valeurs.",
                "La derniere case de la ligne Z fournit la valeur optimale.",
            ],
            font_size=18,
            width=4.4,
        )
        explanation.next_to(result_lines, DOWN, buff=0.35).align_to(result_title, LEFT)

        z_row = table.get_rows()[-1]
        z_box = SurroundingRectangle(z_row, color=SUCCESS, stroke_width=4, buff=0.08)

        self.play(FadeIn(table, shift=UP * 0.15))
        self.play(Create(z_box))
        self.play(FadeIn(result_panel), FadeIn(result_title))
        self.play(FadeIn(result_lines, shift=UP * 0.12))
        self.play(FadeIn(explanation, shift=UP * 0.12))
        self.wait(2)


class ConclusionScene(SimplexBaseScene):
    def construct(self) -> None:
        title = self.make_title(
            "Resume final",
            "Le simplexe suit toujours la meme mecanique logique",
        )
        self.play(FadeIn(title))

        panel = self.make_panel(12.2, 5.0)
        panel.move_to(DOWN * 0.5)

        steps = VGroup(
            self.make_step_badge("1. Forme standard"),
            self.make_step_badge("2. Tableau initial"),
            self.make_step_badge("3. Variable entrante"),
            self.make_step_badge("4. Variable sortante"),
            self.make_step_badge("5. Pivot"),
            self.make_step_badge("6. Nouveau tableau"),
            self.make_step_badge("7. Test optimal"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        steps.scale(0.9)
        steps.move_to(panel.get_center()).shift(LEFT * 3.15)

        arrows = VGroup()
        for index in range(len(steps) - 1):
            arrows.add(
                Arrow(
                    steps[index].get_bottom() + DOWN * 0.03,
                    steps[index + 1].get_top() + UP * 0.03,
                    buff=0.06,
                    color=SOFT,
                    stroke_width=4,
                )
            )

        closing = self.make_bullets(
            [
                "Le coeur de la methode est le pivotage.",
                "Chaque pivot conserve la faisabilite et cherche une meilleure valeur de Z.",
                "Avec de l'entrainement, la lecture des tableaux devient tres naturelle.",
            ],
            font_size=20,
            width=4.8,
        )
        closing.move_to(panel.get_center()).shift(RIGHT * 2.85)

        self.play(FadeIn(panel))
        self.play(FadeIn(steps, shift=UP * 0.15), LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.08))
        self.play(FadeIn(closing, shift=UP * 0.15))
        self.wait(2)
