import secrets
from pathlib import Path


def generate_api_key() -> str:
	return secrets.token_hex(32)


def update_env_file(key: str, value: str) -> None:
	lines = []
	found = False

	path = Path('.env')

	if path.exists():
		with path.open('r', encoding='utf-8') as f:
			for line in f:
				if line.strip().startswith(f'{key}='):
					lines.append(f'{key}={value}\n')
					found = True
				else:
					lines.append(line)

	if not found:
		lines.append(f'{key}={value}\n')

	with path.open('w', encoding='utf-8') as f:
		f.writelines(lines)


def main():
	api_key = generate_api_key()
	update_env_file('X_API_KEY', api_key)
	print('API-ключ успешно сгенерирован и сохранен в .env')


if __name__ == '__main__':
	main()
