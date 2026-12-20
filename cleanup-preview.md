# 清理预览：先点名，不动手

先从可核实的建单记录和当前歌单列表生成清单。不能光看名字猜是谁建的。下面两条是虚构示例，别把自己的歌单数据或账号资料提交到 GitHub。

```json
[
  {"id":"sample-1","title":"01.03｜听完再走 · Soul","kind":"daily-discovery","playlist_date":"2027-01-03","created_by":"assistant","verified_creation":true},
  {"id":"sample-2","title":"01.03｜自己收藏","kind":"daily-discovery","playlist_date":"2027-01-03","created_by":"user","verified_creation":true}
]
```

存成 `manifest.json` 后，在仓库根目录运行：

```bash
python3 cleanup_preview.py manifest.json --today 2027-01-04
```

也可用 `--timezone Asia/Shanghai` 按当地日期判断。`keep: true` 的歌单会保留。重复 ID、来源不明、日期和标题对不上、当天或未来的歌单都跳过。输出是名单，不会联网或删除。实际清理前还要有用户授权，并在音乐 App 里对上活的那张歌单。
