# Knowledge Graph

本页是知识图谱入口。每个模型页的 `关联模型` 都是图谱边。

## Mermaid Preview

```mermaid
graph TD
  WM_001["WM-001"] --> WM_005["WM-005"]
  WM_001["WM-001"] --> WM_012["WM-012"]
  WM_001["WM-001"] --> WM_014["WM-014"]
  WM_001["WM-001"] --> WM_022["WM-022"]
  WM_001["WM-001"] --> WM_029["WM-029"]
  WM_001["WM-001"] --> WM_030["WM-030"]
  WM_002["WM-002"] --> WM_005["WM-005"]
  WM_002["WM-002"] --> WM_007["WM-007"]
  WM_002["WM-002"] --> WM_014["WM-014"]
  WM_002["WM-002"] --> WM_024["WM-024"]
  WM_002["WM-002"] --> WM_025["WM-025"]
  WM_002["WM-002"] --> WM_026["WM-026"]
  WM_003["WM-003"] --> WM_013["WM-013"]
  WM_003["WM-003"] --> WM_015["WM-015"]
  WM_003["WM-003"] --> WM_017["WM-017"]
  WM_003["WM-003"] --> WM_020["WM-020"]
  WM_003["WM-003"] --> WM_028["WM-028"]
  WM_003["WM-003"] --> WM_030["WM-030"]
  WM_004["WM-004"] --> WM_011["WM-011"]
  WM_004["WM-004"] --> WM_013["WM-013"]
  WM_004["WM-004"] --> WM_017["WM-017"]
  WM_004["WM-004"] --> WM_019["WM-019"]
  WM_004["WM-004"] --> WM_021["WM-021"]
  WM_004["WM-004"] --> WM_025["WM-025"]
  WM_005["WM-005"] --> WM_014["WM-014"]
  WM_005["WM-005"] --> WM_022["WM-022"]
  WM_005["WM-005"] --> WM_023["WM-023"]
  WM_006["WM-006"] --> WM_007["WM-007"]
  WM_006["WM-006"] --> WM_024["WM-024"]
  WM_006["WM-006"] --> WM_025["WM-025"]
  WM_006["WM-006"] --> WM_026["WM-026"]
  WM_006["WM-006"] --> WM_027["WM-027"]
  WM_007["WM-007"] --> WM_025["WM-025"]
  WM_007["WM-007"] --> WM_027["WM-027"]
  WM_007["WM-007"] --> WM_030["WM-030"]
  WM_008["WM-008"] --> WM_009["WM-009"]
  WM_008["WM-008"] --> WM_010["WM-010"]
  WM_008["WM-008"] --> WM_016["WM-016"]
  WM_008["WM-008"] --> WM_019["WM-019"]
  WM_008["WM-008"] --> WM_021["WM-021"]
  WM_008["WM-008"] --> WM_025["WM-025"]
  WM_009["WM-009"] --> WM_015["WM-015"]
  WM_009["WM-009"] --> WM_021["WM-021"]
  WM_009["WM-009"] --> WM_025["WM-025"]
  WM_009["WM-009"] --> WM_026["WM-026"]
  WM_010["WM-010"] --> WM_016["WM-016"]
  WM_010["WM-010"] --> WM_017["WM-017"]
  WM_010["WM-010"] --> WM_025["WM-025"]
  WM_010["WM-010"] --> WM_030["WM-030"]
  WM_011["WM-011"] --> WM_012["WM-012"]
  WM_011["WM-011"] --> WM_017["WM-017"]
  WM_011["WM-011"] --> WM_018["WM-018"]
  WM_011["WM-011"] --> WM_028["WM-028"]
  WM_012["WM-012"] --> WM_014["WM-014"]
  WM_012["WM-012"] --> WM_022["WM-022"]
  WM_012["WM-012"] --> WM_023["WM-023"]
  WM_012["WM-012"] --> WM_029["WM-029"]
  WM_013["WM-013"] --> WM_015["WM-015"]
  WM_013["WM-013"] --> WM_021["WM-021"]
  WM_013["WM-013"] --> WM_024["WM-024"]
  WM_013["WM-013"] --> WM_028["WM-028"]
  WM_014["WM-014"] --> WM_023["WM-023"]
  WM_014["WM-014"] --> WM_024["WM-024"]
  WM_014["WM-014"] --> WM_029["WM-029"]
  WM_015["WM-015"] --> WM_020["WM-020"]
  WM_015["WM-015"] --> WM_025["WM-025"]
  WM_015["WM-015"] --> WM_026["WM-026"]
  WM_015["WM-015"] --> WM_030["WM-030"]
  WM_016["WM-016"] --> WM_018["WM-018"]
  WM_016["WM-016"] --> WM_021["WM-021"]
  WM_016["WM-016"] --> WM_025["WM-025"]
  WM_017["WM-017"] --> WM_018["WM-018"]
  WM_017["WM-017"] --> WM_028["WM-028"]
  WM_018["WM-018"] --> WM_019["WM-019"]
  WM_018["WM-018"] --> WM_023["WM-023"]
  WM_019["WM-019"] --> WM_020["WM-020"]
  WM_019["WM-019"] --> WM_021["WM-021"]
  WM_019["WM-019"] --> WM_026["WM-026"]
  WM_019["WM-019"] --> WM_027["WM-027"]
  WM_020["WM-020"] --> WM_021["WM-021"]
  WM_020["WM-020"] --> WM_026["WM-026"]
  WM_022["WM-022"] --> WM_023["WM-023"]
  WM_022["WM-022"] --> WM_029["WM-029"]
  WM_022["WM-022"] --> WM_030["WM-030"]
  WM_023["WM-023"] --> WM_024["WM-024"]
  WM_024["WM-024"] --> WM_030["WM-030"]
  WM_025["WM-025"] --> WM_026["WM-026"]
  WM_025["WM-025"] --> WM_027["WM-027"]
  WM_026["WM-026"] --> WM_027["WM-027"]
  WM_028["WM-028"] --> WM_029["WM-029"]
  WM_029["WM-029"] --> WM_030["WM-030"]
```

## 模型节点

- [WM-001 Incentives（激励机制）](../models/WM-001 Incentives（激励机制）/README.md)
- [WM-002 Information Asymmetry（信息不对称）](../models/WM-002 Information Asymmetry（信息不对称）/README.md)
- [WM-003 Feedback Loops（反馈回路）](../models/WM-003 Feedback Loops（反馈回路）/README.md)
- [WM-004 Path Dependence（路径依赖）](../models/WM-004 Path Dependence（路径依赖）/README.md)
- [WM-005 Principal-Agent Problem（委托代理问题）](../models/WM-005 Principal-Agent Problem（委托代理问题）/README.md)
- [WM-006 Survivorship Bias（幸存者偏差）](../models/WM-006 Survivorship Bias（幸存者偏差）/README.md)
- [WM-007 Confirmation Bias（确认偏差）](../models/WM-007 Confirmation Bias（确认偏差）/README.md)
- [WM-008 Opportunity Cost（机会成本）](../models/WM-008 Opportunity Cost（机会成本）/README.md)
- [WM-009 Trade-offs（权衡取舍）](../models/WM-009 Trade-offs（权衡取舍）/README.md)
- [WM-010 Marginal Effect（边际效应）](../models/WM-010 Marginal Effect（边际效应）/README.md)
- [WM-011 Network Effects（网络效应）](../models/WM-011 Network Effects（网络效应）/README.md)
- [WM-012 Game Theory（博弈论）](../models/WM-012 Game Theory（博弈论）/README.md)
- [WM-013 Systems Thinking（系统思维）](../models/WM-013 Systems Thinking（系统思维）/README.md)
- [WM-014 Trust（信任）](../models/WM-014 Trust（信任）/README.md)
- [WM-015 Second-order Thinking（二阶思维）](../models/WM-015 Second-order Thinking（二阶思维）/README.md)
- [WM-016 Pareto Principle（二八法则）](../models/WM-016 Pareto Principle（二八法则）/README.md)
- [WM-017 Compounding（复利）](../models/WM-017 Compounding（复利）/README.md)
- [WM-018 Leverage（杠杆）](../models/WM-018 Leverage（杠杆）/README.md)
- [WM-019 Optionality（选择权）](../models/WM-019 Optionality（选择权）/README.md)
- [WM-020 Anti-fragility（反脆弱）](../models/WM-020 Anti-fragility（反脆弱）/README.md)
- [WM-021 Constraints（约束条件）](../models/WM-021 Constraints（约束条件）/README.md)
- [WM-022 Incentive Compatibility（激励相容）](../models/WM-022 Incentive Compatibility（激励相容）/README.md)
- [WM-023 Power & Responsibility（权力与责任）](../models/WM-023 Power & Responsibility（权力与责任）/README.md)
- [WM-024 Information Flow（信息流）](../models/WM-024 Information Flow（信息流）/README.md)
- [WM-025 Decision Making（决策）](../models/WM-025 Decision Making（决策）/README.md)
- [WM-026 Risk（风险）](../models/WM-026 Risk（风险）/README.md)
- [WM-027 Probability（概率）](../models/WM-027 Probability（概率）/README.md)
- [WM-028 Emergence（涌现）](../models/WM-028 Emergence（涌现）/README.md)
- [WM-029 Nash Equilibrium（纳什均衡）](../models/WM-029 Nash Equilibrium（纳什均衡）/README.md)
- [WM-030 Goodhart's Law（古德哈特定律）](../models/WM-030 Goodhart's Law（古德哈特定律）/README.md)
