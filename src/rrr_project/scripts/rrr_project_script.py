"""營業額分析命令列介面"""

import json

import click

from rrr_project.analysis import analyze_csv


@click.command()
@click.option(
    "--input",
    "input_file",
    required=True,
    type=click.Path(exists=True, dir_okay=False),
    help="輸入 CSV 檔案路徑",
)
@click.version_option()
def rrr_project_cli(input_file):
    """執行台灣產業營業額分析"""
    try:
        # 呼叫共用分析函數
        result = analyze_csv(input_file)

    except (ValueError, OSError) as error:
        raise click.ClickException(str(error)) from error

    # 輸出 JSON 分析結果
    click.echo(json.dumps(result, ensure_ascii=False, indent=2))
