# 贝大脑 · basedanao

> 铭文：贝叶藏经，中枢有脑

## 逻辑本体

只读镜像体：远端共享大脑为经，本地为贝叶藏经阁；同步只取不写，增值单独入中枢，原典永不改动。

## 架构

```
src/basedanao/
├── core.py    # sync 增量比对算子
├── cli.py
└── ...
tests/test_core.py
```

## 算子注册

- `basedanao.sync.v1`
- `basedanao.promote.v1`

## 用法

```
python -c "from basedanao.core import sync; sync(local, remote)"
```
