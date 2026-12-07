|  | 1.3 (Single State) | 1.5 (Constant Velocity) | 1.7 (Angle + Derivation)|
|---|---|---|---|
| State x (filter estimates) | [T] | [T,r] | [θ, b] |
| Input u (measurement, continues states) | 0.1 (given) | none | gyroscpoe ω |
| Measurement z (calibrates)| termometer | termometer | angle reference |
| F | 1 | [[1,dt],[0,1]] | [[1,-dt],[0,1]] |
| B | 1 | none | [[dt],[0]] |
| H | 1 | [1,0] | [1,0] |
| Q | σ_T² | diag(σ_T², Q_r) | diag((σ_n·dt)², σ_rw²·dt) |
| R | σ² | σ² | Z_SIGMA² |
| X0, P0 | z₀, R | [z₀,0] , diag(R,1) | [z₀, 0], diag(R,1) |  