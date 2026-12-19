# Salesforce Marketing Cloud Engagement — 미발송 진단

발송 대상 수와 실제 발송 수가 다를 때, **무엇을 보호하고 무엇을 고칠지** 판단하는 운영 자료입니다. Salesforce 공식 자료를 바탕으로 사유 분류 기준과 가상 CSV 검토기를 만들었습니다.

> 핵심 기준: 수신거부 등 보호 대상은 계속 제외하고, 고칠 수 있는 오류는 원천 데이터·콘텐츠를 확인하며, 기준에 없는 사유는 사람 검토 전까지 보류합니다.

## 먼저 보기

- [가상 사례 세 건으로 판단 기준 확인](./MC_과제_공개요약_20261118_v1.md) — 문제, 설계 선택, 분류 결과, 검증과 한계
- [가상 입력 CSV로 분류 데모 열기](https://jhheo51-arch.github.io/jhheo51-arch/sfmc-not-sent-demo-20261123-v1.html)
- [로컬 검토기와 실행 방법](./not_sent_demo/README.md)
- [검토 결과 CSV](./not_sent_demo/results/reviewed_rows.csv) · [집계 JSON](./not_sent_demo/results/summary.json)

## 확인한 범위

2026-11-23 로컬에서 가상 입력 8행 중 선택한 발송의 7행을 검토했습니다. 자동 검사 4개가 보호 대상 재발송 방지, JobID 필터, 중복 구독자 및 필수 열 누락 시 중단을 확인했습니다. 샘플 분류는 보호 유지 4건, 원천 확인 1건, 콘텐츠 확인 1건, 사람 확인 1건이며 자동 재발송은 0건입니다.

**한계:** 가상 입력에 대한 로컬 분류와 저장을 확인한 결과입니다. 실제 Marketing Cloud 계정 설정, 추출 파일, 발송이나 운영 효과는 검증하지 않았습니다. 실제 계정에서 사용할 때는 계정별 사유·구독 상태·제외 정책에 맞춰 다시 시험해야 합니다.

## 관련 포트폴리오

- [CRM LOOP](https://github.com/jhheo51-arch/crm-loop) — 공개 거래 기록 분석과 캠페인 설계
- [Aurora Owners 360](https://github.com/jhheo51-arch/aurora-owners-360) — Salesforce Developer Edition의 CRM 구현
- [공개 이력서](https://jhheo51-arch.github.io/jhheo51-arch/resume.html) · [HTML 포트폴리오](https://jhheo51-arch.github.io/jhheo51-arch/)

Salesforce Help의 [Not Sent 추출 안내](https://help.salesforce.com/s/articleView?id=000392619&language=en_US&type=1)와 [발송 문제 해결 안내](https://help.salesforce.com/s/articleView?id=000389518&language=en_US&type=1)를 기준 자료로 사용했습니다.
