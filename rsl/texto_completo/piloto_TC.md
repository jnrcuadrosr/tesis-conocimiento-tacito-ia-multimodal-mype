# Piloto de calibración del texto completo: 10 registros (modificación 9)

- Regla: `random.Random(20261101).shuffle(sorted(ids))` por estrato; 7 de bases de datos y 3 de otras vías, entre los 29 con PDF en disco el 15/11/2026; se saltan los PDF que no corresponden a su registro.
- PDF descartados por no corresponder al registro: R0173.
- Generada por `fuente/lab06/analisis/piloto_TC.py`. Se versiona antes de que R2 cribe.

| ID | Estrato | SHA-256 del PDF |
|---|---|---|
| R0129 | bases | `6d6ad094e85373721ef5b2b5ac47b93872ecb4668548c803dbc4a67bb9124f00` |
| R0134 | bases | `e7864bc4105e68bfe2a0c925b48cf59e5b398aa9a78b8fb84aeaebddbff29128` |
| R0228 | bases | `0e7283967ee4aca9668e193f3314937f97a1fc6ef6d3f65c85ae7c5e2a2650d6` |
| R0250 | bases | `7010a8cd8a575cf54e1c1c4971f6c189632f01d791c3d70ef3576692cede0a67` |
| R0301 | bases | `210787b7f91fd555300ce9961b55688f67a0f457099269c685be37f53bce5d98` |
| R0324 | bases | `80048ee7ec3b47dbe641903329c1d5a725481372c280a7000353272da3402378` |
| R0358 | bases | `98f741005400f66b5912c7ddb7aa6fe256149f2a41314e9a2f80c193667a2782` |
| R0389 | otras | `7ef4bb398a932dcbf9c035d01d926aefc0981f3e0df35c4aee68877f3e809b29` |
| R0409 | otras | `bbe4ec2547f8aef21fefa3dadde4a1298eebb1251ab58e75b2c8c7f8bcb8044d` |
| R0412 | otras | `de9f808689a6224a5ae80d2f1914d1bb9c76416190273496e8f3150105771d68` |
