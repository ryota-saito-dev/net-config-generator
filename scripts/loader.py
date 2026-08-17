import sys
import yaml

def load_yaml(file_path):
  """
  yml形式の定義ファイルを読み込み、
  辞書型を返す
  """
  try:
    with open(file_path, 'r', encoding='utf-8') as f:
      return yaml.safe_load(f)
  except FileNotFoundError as e:
    raise FileNotFoundError(f"ファイルが見つかりません: {file_path}") from e
  except yaml.YAMLError as e:
    raise ValueError(f"YAMLの構文エラーです: {e}") from e

if __name__ == '__main__':
  test_file = "sample_config.yml"
  try:
    data = load_yaml(test_file)
    print("読み込み成功", data)
  except Exception as e:
    print(f"エラー発生: {e}", file=sys.stderr)
    sys.exit(1)