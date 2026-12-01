
import requests
import sys


def delete_post(url, user_id):
    response = requests.delete(f"{url}/{user_id}", timeout=10)

    if response.status_code == 404:
        return 404

    response.raise_for_status()
    return response.status_code


def create_post(url, title, body, user_id):
    data = {
        "title": title,
        "body": body,
        "userId": user_id
    }

    response = requests.post(url, json=data, timeout=10)
    response.raise_for_status()
    return response.json()


def list_posts(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


def get_post(url, post_id):
    response = requests.get(f"{url}/{post_id}", timeout=10)

    if response.status_code == 404:
        return None

    response.raise_for_status()
    return response.json()


def main():
    url = "https://jsonplaceholder.typicode.com/posts"

    try:
        while True:
            method = input(
                "Method (GET, POST, DELETE) or Q to quit: "
            ).strip().upper()

            if method == "Q":
                print("Bye!")
                return 0

            if method not in ["GET", "POST", "DELETE"]:
                print("please type GET, POST or DELETE")
                continue

            try:
                if method == "GET":
                    while True:
                        post_id = input(
                            "Post id (press Enter for all posts): "
                        ).strip()

                        if post_id == "":
                            break

                        if not post_id.isdigit() or int(post_id) <= 0:
                            print("post id must be a whole number above 0")
                            continue

                        break

                    if post_id == "":
                        result = list_posts(url)
                        print(f"{len(result)} posts, the first 5:")

                        for post in result[:5]:
                            print(f"{post['id']}. {post['title']}")

                    else:
                        result = get_post(url, int(post_id))

                        if result is None:
                            print(f"post {post_id} not found")
                        else:
                            print(f"userId: {result['userId']}")
                            print(f"id: {result['id']}")
                            print(f"Title: {result['title']}")
                            print(f"Body: {result['body']}")

                elif method == "POST":
                    while True:
                        title = input("Title: ").strip()

                        if title:
                            break

                        print("title cant be empty")

                    while True:
                        body = input("Body: ").strip()

                        if body:
                            break

                        print("Body cant be empty")

                    while True:
                        userid = input("user id: ").strip()

                        if userid.isdigit() and int(userid) > 0:
                            break

                        print("user id must be a whole number above 0")

                    result = create_post(url, title, body, int(userid))

                    print(f"Created post {result['id']} (status 201).")
                    print(f"Post {result['id']} by user {result['userId']}")
                    print(f"Title: {result['title']}")
                    print(f"\n{result['body']}")

                elif method == "DELETE":
                    while True:
                        post_id = input("Post id to delete: ").strip()

                        if post_id.isdigit() and int(post_id) > 0:
                            break

                        print("post id must be a whole number above 0")

                    result = delete_post(url, int(post_id))

                    if result == 404:
                        print(f"post {post_id} not found")
                    else:
                        print(f"Deleted post {post_id} (status {result}).")
                        print(
                            "Note: JSONPlaceholder only pretends. "
                            "GET it again and it's still there."
                        )

            except requests.exceptions.RequestException as exc:
                print(f"error: request failed: {exc}", file=sys.stderr)
                continue

    except (KeyboardInterrupt, EOFError):
        print("\nBye!")
        return 0


if __name__ == "__main__":
    sys.exit(main())
