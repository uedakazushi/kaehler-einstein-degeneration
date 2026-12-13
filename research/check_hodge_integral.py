"""三角形サイクル格子の有限次数での整数検算 (d = 5, 6, 7).

依存: Python 3, SymPy (python -m pip install sympy).
実行: リポジトリ直下で python research/check_hodge_integral.py
結果は小さい JSON として標準出力へ出す。浮動小数点は用いない。

頂点 1 を含む四面体の境界からサイクルを作り、三角形鎖の標準内積で
Gram 行列を計算する。外冪の Gram 公式は実装に使用しない。
この検算は一般次数の証明、深度射影の整数像の飽和性、Picard--Lefschetz
公式の幾何への適用、または Kähler--Einstein 解析を検証するものではない。
対応する一般証明: papers/sections/hd_hodge_monodromy.tex.
"""

import json
from itertools import combinations
from math import comb

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


def boundary_matrix(faces, simplices):
    """増加順に向きを付けた単体の符号付き境界行列。"""
    row = {face: i for i, face in enumerate(faces)}
    matrix = sp.zeros(len(faces), len(simplices))
    for column, simplex in enumerate(simplices):
        for k in range(len(simplex)):
            face = simplex[:k] + simplex[k + 1 :]
            matrix[row[face], column] = (-1) ** k
    return matrix


def check_degree(d):
    vertices = tuple(range(1, d + 1))
    edges = list(combinations(vertices, 2))
    triangles = list(combinations(vertices, 3))
    tetrahedra = [(1,) + face for face in combinations(vertices[1:], 3)]
    boundary = boundary_matrix(edges, triangles)
    cycles = boundary_matrix(triangles, tetrahedra)
    rank = len(tetrahedra)

    assert boundary * cycles == sp.zeros(len(edges), rank)
    # 各列の頂点 1 を含まない唯一の三角形の係数は +1。
    # この左逆が列格子の原始性を与え、核との階数一致から整数基底となる。
    free_rows = [i for i, face in enumerate(triangles) if 1 not in face]
    assert cycles.extract(free_rows, range(rank)) == sp.eye(rank)
    boundary_rank = boundary.rank()
    assert boundary_rank + rank == len(triangles)
    assert rank == comb(d - 1, 3)

    gram = cycles.T * cycles
    smith = smith_normal_form(gram, domain=sp.ZZ)
    diagonal = [abs(int(smith[i, i])) for i in range(rank)]
    assert smith == sp.diag(*(smith[i, i] for i in range(rank)))
    expected = [1] * comb(d - 2, 3) + [d] * comb(d - 2, 2)
    assert diagonal == expected

    result = {
        "d": d,
        "triangles": len(triangles),
        "boundary_rank": boundary_rank,
        "cycle_rank": rank,
        "boundary_zero": True,
        "projection_identity": True,
        "primitive_cycle_basis": True,
        "smith_diagonal": diagonal,
    }
    if d == 5:
        # [1,2,3,4,5] の境界から各四面体へ誘導される向きに直す。
        signs = [
            (-1) ** vertices.index(next(v for v in vertices if v not in tetra))
            for tetra in tetrahedra
        ]
        orientation = sp.diag(*signs)
        assert orientation * gram * orientation == 5 * sp.eye(4) - sp.ones(4)
        result["quintic_gram_5I_minus_J"] = True
    return result


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "check": "triangle_cycle_lattice",
                "sympy_version": sp.__version__,
                "scope": "finite exact checks; not a general or analytic proof",
                "cases": [check_degree(d) for d in (5, 6, 7)],
            },
            separators=(",", ":"),
        )
    )
