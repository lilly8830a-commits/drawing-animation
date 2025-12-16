import argparse
from textwrap import dedent


def bullet_list(items: list[str]) -> str:
    """Return a bullet list formatted with dashes."""
    return "\n".join(f"- {item}" for item in items)


class MangaDrawingAdvisor:
    """Provide sketch plans, drawing tips, and critique prompts for manga art."""

    def sketch_outline(self, concept: str, pose: str, mood: str) -> str:
        """Build a loose sketch flow tailored to the concept."""
        steps = [
            f"실루엣: '{concept}'의 느낌을 살리는 큰 실루엣을 먼저 잡고, 동작선은 '{pose}'에 맞춰 한 번에 긋습니다.",
            "머리 가이드: 원/타원 후 중앙/눈/코 가이드라인을 얇게 표시합니다.",
            "몸통 블록: 가슴·골반을 박스(상자)로, 팔·다리를 실린더로 단순화해 기울기와 원근을 확인합니다.",
            "손·발 배치: 손은 덩어리(장갑 모양)로, 발은 신발 박스로 두고 방향만 확인합니다.",
            f"의상 흐름: '{concept}' 특징 소품이나 의상(장식/무기/헤어핀 등)은 덩어리만 잡고 접힘 방향을 화살표로 표시합니다.",
            f"표정: '{mood}' 분위기가 드러나게 눈꺼풀·눈썹·입꼬리 각도를 러프하게 조정합니다.",
        ]
        return "\n".join([
            "[밑그림 스케치 플로우]",
            bullet_list(steps),
        ])

    def drawing_tips(self, concept: str, mood: str) -> str:
        """Provide practical tips for clean linework and coloring."""
        tips = [
            f"라인: 가까운 부분과 그림자 라인은 두껍게, 멀고 밝은 부분은 얇게. '{concept}'의 실루엣이 선명하게 나오게 두께 대비를 줍니다.",
            "브러시 스트로크: 손목 대신 팔을 크게 써서 큰 곡선을 한 번에 그립니다. 러프→클린업 단계를 분리합니다.",
            "머리카락: 흐름을 큰 덩어리 3~4개로 나눈 뒤, 하이라이트는 한두 개 큰 블록으로 단순화합니다.",
            "명암: 먼저 그레이스케일로 밝고 어두운 덩어리(큰 그림자 1~2단)를 잡은 뒤 색을 올리면 톤이 안정됩니다.",
            "구도: 삼등분/대각선 구도로 시선을 얼굴과 주요 소품으로 유도합니다. 배경 명도는 캐릭터와 반대로 두어 대비를 만듭니다.",
            f"감정 연출: '{mood}' 느낌을 살리려면 눈꺼풀 각도·눈썹 높이·입꼬리 기울기를 먼저 결정하고 그 외 요소를 맞춥니다.",
            "마무리: 림라이트나 가장 밝은 하이라이트를 1~2곳만 찍어 포인트를 줍니다.",
        ]
        return "\n".join([
            "[그리기 팁]",
            bullet_list(tips),
        ])

    def critique_template(self, concept: str, pose: str, mood: str) -> str:
        """Offer a self-review checklist and possible fixes."""
        good_checks = [
            f"포커스: '{concept}'의 핵심 포인트(얼굴, 상징 소품)가 첫눈에 들어오는가?",
            f"동세: 라인 오브 액션이 '{pose}' 동작을 한 선으로 보여 주는가?",
            "실루엣: 팔·다리가 서로 겹치지 않아 형태가 읽히는가?",
            "선 굵기: 두꺼운/얇은 라인 대비가 깊이를 만들어 주는가?",
            "명암: 큰 명암 덩어리가 두세 개로 정리되어 있는가?",
            f"감정: 눈·눈썹·입꼬리로 '{mood}' 분위기가 전달되는가?",
        ]
        fix_ideas = [
            "동작선이 약하면 상반신~골반을 하나의 큰 곡선으로 다시 긋고, 팔다리 각도를 재조정합니다.",
            "실루엣이 겹치면 팔/다리 사이에 빈 공간(negative space)을 더 만듭니다.",
            "선이 지저분하면 러프와 클린업 레이어를 분리하고, 클린업은 큰 덩어리부터 한 번에 그립니다.",
            "명암이 흐리면 빛 방향을 하나 정하고, 그림자 경계는 단단하게, 하이라이트는 두세 곳으로 제한합니다.",
            "색이 탁하면 한정 팔레트(밝은색 2~3, 어두운색 1~2)로 줄이고, 채도를 낮춘 배경 위에 포인트 색을 올립니다.",
        ]
        return "\n".join([
            "[셀프 평가 체크리스트]",
            bullet_list(good_checks),
            "",
            "[수정 아이디어]",
            bullet_list(fix_ideas),
        ])

    def build_report(self, concept: str, pose: str, mood: str) -> str:
        """Combine all sections for the CLI output."""
        sections = [
            self.sketch_outline(concept, pose, mood),
            self.drawing_tips(concept, mood),
            self.critique_template(concept, pose, mood),
        ]
        return "\n\n" + "\n\n".join(sections) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="일본 만화 스타일 캐릭터를 위한 스케치 플로우, 그리기 팁, 셀프 평가 체크리스트를 생성합니다.",
    )
    parser.add_argument("concept", help="캐릭터/소품 키워드 예: '검객 소녀', '하이테크 탐정' 등")
    parser.add_argument(
        "--pose",
        default="역동적인 액션",
        help="포즈나 동세 설명 예: '점프 베기', '달리며 사격', '의자에 앉아 독서'",
    )
    parser.add_argument(
        "--mood",
        default="결의",
        help="분위기나 감정 예: '차분', '분노', '쾌활', '긴장'",
    )
    args = parser.parse_args()

    advisor = MangaDrawingAdvisor()
    print(advisor.build_report(args.concept, args.pose, args.mood))


if __name__ == "__main__":
    main()
