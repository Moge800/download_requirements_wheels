# Download Requirements Wheels

A simple Python utility to download wheel files for all packages specified in a requirements.txt file.

## Features

- Downloads wheel files for all packages in a requirements file
- Automatically updates pip to the latest version before downloading
- Creates output directory if it doesn't exist
- Progress tracking with download counters
- Error handling and reporting for failed downloads
- Cross-platform support (Python script + PowerShell launcher for Windows)

## Requirements

- Python 3.6 or higher
- pip (Python package installer)

## Usage

### Method 1: Direct Python Execution

```bash
python main.py [requirements_file] [output_directory]
```

**Parameters:**
- `requirements_file` (optional): Path to requirements file (default: `requirements.txt`)
- `output_directory` (optional): Directory to save wheel files (default: `downloads`)

**Examples:**

```bash
# Use default requirements.txt and downloads directory
python main.py

# Specify custom requirements file
python main.py my_requirements.txt

# Specify both requirements file and output directory
python main.py my_requirements.txt my_wheels
```

### Method 2: PowerShell Launcher (Windows)

```powershell
./launch.ps1
```

The PowerShell script provides an interactive interface that prompts for:
- Requirements file path (default: `requirements.txt`)
- Output directory (default: `downloads`)

## Example

1. Create a `requirements.txt` file:
```txt
requests==2.28.0
numpy>=1.21.0
flask
```

2. Run the downloader:
```bash
python main.py requirements.txt wheels_output
```

3. The tool will download all wheel files and their dependencies to the `wheels_output` directory.

## Output

The tool provides detailed feedback including:
- Progress for each package download
- Total number of successfully downloaded files
- List of any failed downloads
- Final summary with file counts

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

# Requirements Wheel ダウンロードツール

requirements.txt ファイルに指定されたすべてのパッケージのwheelファイルをダウンロードするシンプルなPythonユーティリティです。

## 機能

- requirements ファイル内の全パッケージのwheelファイルをダウンロード
- ダウンロード前に pip を自動的に最新バージョンに更新
- 出力ディレクトリが存在しない場合は自動作成
- ダウンロードカウンターによる進捗追跡
- 失敗したダウンロードのエラーハンドリングと報告
- クロスプラットフォーム対応（Pythonスクリプト + Windows用PowerShellランチャー）

## 動作要件

- Python 3.6 以上
- pip（Pythonパッケージインストーラー）

## 使用方法

### 方法1: Python直接実行

```bash
python main.py [requirements_file] [output_directory]
```

**パラメータ:**
- `requirements_file` (オプション): requirementsファイルのパス (デフォルト: `requirements.txt`)
- `output_directory` (オプション): wheelファイルを保存するディレクトリ (デフォルト: `downloads`)

**使用例:**

```bash
# デフォルトのrequirements.txtとdownloadsディレクトリを使用
python main.py

# カスタムrequirementsファイルを指定
python main.py my_requirements.txt

# requirementsファイルと出力ディレクトリの両方を指定
python main.py my_requirements.txt my_wheels
```

### 方法2: PowerShellランチャー（Windows）

```powershell
./launch.ps1
```

PowerShellスクリプトは以下の項目の入力を求めるインタラクティブなインターフェースを提供します：
- requirementsファイルのパス (デフォルト: `requirements.txt`)
- 出力ディレクトリ (デフォルト: `downloads`)

## 使用例

1. `requirements.txt` ファイルを作成:
```txt
requests==2.28.0
numpy>=1.21.0
flask
```

2. ダウンローダーを実行:
```bash
python main.py requirements.txt wheels_output
```

3. ツールは全てのwheelファイルとその依存関係を `wheels_output` ディレクトリにダウンロードします。

## 出力

ツールは以下の詳細なフィードバックを提供します：
- 各パッケージダウンロードの進捗
- 正常にダウンロードされたファイルの総数
- 失敗したダウンロードのリスト
- ファイル数を含む最終サマリー

## ライセンス

このプロジェクトはMITライセンスの下でライセンスされています - 詳細は [LICENSE](LICENSE) ファイルを参照してください。