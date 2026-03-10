import sys


def get_paths(length, step):
  current = 1
  path=[]
  while True:
    path.append(str(current))
    current = (current + step - 2) % length + 1
    if current == 1:
      break

  #print(f"the path: {path}")
  return "".join(path)


def check_arguments(argv):
  if len(argv) != 5:
    return False
  for i in argv[1:]:
    try:
      if int(i) < 1:
        return False
    except ValueError:
        return False
  return True

def calculate_paths(argv):
  n1, m1 = int(argv[1]), int(argv[2])
  n2, m2 = int(argv[3]), int(argv[4])
  #print(f'args: {n1}, {m1}, {n2}, {m2}')
  print(get_paths(n1, m1) + get_paths(n2, m2))

def main():
  if not check_arguments(sys.argv):
    print("Please enter correct arguments (4 positive integers)")
  else:
    calculate_paths(sys.argv)


if __name__ == "__main__":
  main()