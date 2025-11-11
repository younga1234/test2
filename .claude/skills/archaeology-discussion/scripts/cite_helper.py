#!/usr/bin/env python3
"""
발굴조사보고서 고찰 인용 검증 헬퍼

이 스크립트는 고찰 텍스트에서 표·도면·유구·층위 인용을 추출하고,
일관성과 누락을 검증합니다.

사용법:
    python cite_helper.py discussion.md

기능:
    1. 인용 패턴 추출 (표 N, 도 N, 유구 FN, 층 LN)
    2. 인용 형식 일관성 검사
    3. 누락된 인용 탐지 (연속 번호 확인)
    4. 인용 빈도 통계
"""

import re
import sys
from collections import defaultdict, Counter
from pathlib import Path


class CitationChecker:
    """고고학 보고서 인용 검증 클래스"""

    def __init__(self):
        # 인용 패턴 정의 (한국어)
        self.patterns = {
            'table': re.compile(r'표\s*(\d+(?:-\d+)?)', re.UNICODE),
            'figure': re.compile(r'도\s*(\d+(?:-\d+)?)', re.UNICODE),
            'plate': re.compile(r'도판\s*(\d+(?:-\d+)?)', re.UNICODE),
            'photo': re.compile(r'사진\s*(\d+(?:-[a-z])?)', re.UNICODE),
            'feature': re.compile(r'(?:유구\s*)?F(\d+)', re.UNICODE),
            'layer': re.compile(r'(?:층\s*)?L(\d+)', re.UNICODE),
            'layer_kr': re.compile(r'제(\d+)층', re.UNICODE),
        }

        self.citations = defaultdict(list)
        self.stats = defaultdict(Counter)

    def extract_citations(self, text):
        """텍스트에서 모든 인용 추출"""
        for cite_type, pattern in self.patterns.items():
            matches = pattern.findall(text)
            for match in matches:
                # 범위 인용 처리 (예: 표 3-5)
                if '-' in match and cite_type not in ['photo']:
                    try:
                        start, end = map(int, match.split('-'))
                        for num in range(start, end + 1):
                            self.citations[cite_type].append(str(num))
                    except ValueError:
                        self.citations[cite_type].append(match)
                else:
                    self.citations[cite_type].append(match)

        return self.citations

    def check_consistency(self):
        """인용 일관성 검사"""
        issues = []

        # 각 유형별 인용 통계
        for cite_type, cites in self.citations.items():
            self.stats[cite_type] = Counter(cites)

        # 연속성 검사 (숫자만)
        for cite_type in ['table', 'figure', 'plate', 'photo', 'feature', 'layer', 'layer_kr']:
            if cite_type not in self.citations:
                continue

            try:
                numbers = sorted([int(c) for c in self.citations[cite_type] if c.isdigit()])
                if not numbers:
                    continue

                # 누락된 번호 찾기
                full_range = set(range(min(numbers), max(numbers) + 1))
                cited = set(numbers)
                missing = sorted(full_range - cited)

                if missing:
                    issues.append({
                        'type': cite_type,
                        'issue': 'missing_numbers',
                        'missing': missing,
                        'message': f'{cite_type}: 누락된 번호 {missing}'
                    })

            except (ValueError, TypeError):
                continue

        return issues

    def generate_report(self):
        """검증 보고서 생성"""
        report = []
        report.append("=" * 60)
        report.append("발굴조사보고서 인용 검증 보고서")
        report.append("=" * 60)
        report.append("")

        # 1. 인용 통계
        report.append("## 1. 인용 통계")
        report.append("")

        type_names = {
            'table': '표',
            'figure': '도',
            'plate': '도판',
            'photo': '사진',
            'feature': '유구',
            'layer': '층(L)',
            'layer_kr': '층(제N층)'
        }

        for cite_type, counter in self.stats.items():
            type_name = type_names.get(cite_type, cite_type)
            total = sum(counter.values())
            unique = len(counter)
            report.append(f"- {type_name}: 총 {total}회 인용, {unique}개 항목")

        report.append("")

        # 2. 빈도 상위 인용
        report.append("## 2. 인용 빈도 (상위 10개)")
        report.append("")

        for cite_type, counter in self.stats.items():
            if not counter:
                continue
            type_name = type_names.get(cite_type, cite_type)
            report.append(f"### {type_name}")
            for item, count in counter.most_common(10):
                report.append(f"  - {type_name} {item}: {count}회")
            report.append("")

        # 3. 일관성 검사 결과
        report.append("## 3. 일관성 검사")
        report.append("")

        issues = self.check_consistency()
        if issues:
            report.append("⚠️ 다음 문제가 발견되었습니다:")
            report.append("")
            for issue in issues:
                report.append(f"- {issue['message']}")
        else:
            report.append("✅ 인용 일관성에 문제가 없습니다.")

        report.append("")

        # 4. 권장사항
        report.append("## 4. 권장사항")
        report.append("")
        report.append("- 모든 표, 도면, 유구는 최소 1회 이상 인용하세요.")
        report.append("- 인용 형식을 일관되게 유지하세요 (예: '표 3', '도 5').")
        report.append("- 범위 인용 시 '표 3-5' 형식을 사용하세요.")
        report.append("- 유구는 'F1' 또는 '유구 F1' 형식을 일관되게 사용하세요.")
        report.append("")

        report.append("=" * 60)

        return "\n".join(report)

    def list_all_citations(self):
        """모든 인용 목록 출력"""
        type_names = {
            'table': '표',
            'figure': '도',
            'plate': '도판',
            'photo': '사진',
            'feature': '유구',
            'layer': '층(L)',
            'layer_kr': '층(제N층)'
        }

        output = []
        output.append("\n## 전체 인용 목록\n")

        for cite_type, cites in sorted(self.citations.items()):
            if not cites:
                continue

            type_name = type_names.get(cite_type, cite_type)
            unique_sorted = sorted(set(cites), key=lambda x: (len(x), x))

            output.append(f"### {type_name}")
            output.append(f"인용된 항목: {', '.join(unique_sorted)}")
            output.append("")

        return "\n".join(output)


def main():
    """메인 함수"""
    if len(sys.argv) < 2:
        print("사용법: python cite_helper.py <discussion.md>")
        print("\n예시:")
        print("  python cite_helper.py discussion.md")
        sys.exit(1)

    input_file = Path(sys.argv[1])

    if not input_file.exists():
        print(f"❌ 파일을 찾을 수 없습니다: {input_file}")
        sys.exit(1)

    # 파일 읽기
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            text = f.read()
    except Exception as e:
        print(f"❌ 파일 읽기 오류: {e}")
        sys.exit(1)

    # 인용 검증
    checker = CitationChecker()
    checker.extract_citations(text)

    # 보고서 출력
    print(checker.generate_report())
    print(checker.list_all_citations())

    # 결과 파일로 저장
    output_file = input_file.parent / f"{input_file.stem}_citation_report.txt"
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(checker.generate_report())
            f.write("\n\n")
            f.write(checker.list_all_citations())
        print(f"\n✅ 검증 보고서가 저장되었습니다: {output_file}")
    except Exception as e:
        print(f"⚠️ 보고서 저장 실패: {e}")


if __name__ == '__main__':
    main()
