import sys
import platform

def main():
    print(f"Python {sys.version.split()[0]} 环境正常")
    print(f"平台: {platform.platform()}")
    print("中文测试：配置成功")

if __name__ == "__main__":
    main()