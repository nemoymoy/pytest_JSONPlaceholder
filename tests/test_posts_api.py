import pytest
from add_foo import check_fields


class TestPosts:
    """
    Набор тестов для проверки базовых операций REST API на эндпоинте /posts
    JSONPlaceholder.
    """

    @pytest.mark.parametrize(
        "post_id, expected_status",
        [
            (1, 200),
            (100, 200),
            (999, 404),  # несуществующий пост
        ],
    )
    def test_get_post(self, api_session, post_id, expected_status):
        """
        Тест GET-запроса для получения поста по ID.
        Проверяет:
        - статус-код ответа;
        - структуру JSON-ответа;
        - содержимое данных.
        """
        response = api_session.get(f"{api_session.base_url}/posts/{post_id}")

        # Проверка статус-кода
        assert (
            response.status_code == expected_status
        ), f"Ожидаемый статус-код {expected_status}, получен {response.status_code}"

        if expected_status == 200:
            # Проверка структуры JSON для существующих постов
            json_data = response.json()
            assert isinstance(json_data, dict), "Ответ должен быть словарем"
            assert "id" in json_data, "В ответе должен быть ключ 'id'"
            assert "title" in json_data, "В ответе должен быть ключ 'title'"
            assert "body" in json_data, "В ответе должен быть ключ 'body'"
            assert "userId" in json_data, "В ответе должен быть ключ 'userId'"

            # Проверка содержимого данных
            assert json_data["id"] == post_id, f"ID поста должен быть {post_id}"

    def test_get_all_posts(self, api_session):
        """
        Тест GET-запроса для получения всех постов.
        Проверяет:
        - статус-код 200;
        - что ответ — список;
        - наличие хотя бы одного поста;
        - корректность структуры каждого поста.
        """
        response = api_session.get(f"{api_session.base_url}/posts")

        assert (
            response.status_code == 200
        ), f"Ожидаемый статус-код 200, получен {response.status_code}"

        posts = response.json()
        assert isinstance(posts, list), "Ответ должен быть списком"
        assert len(posts) > 0, "Должно быть хотя бы один пост"

        # Проверка структуры первого поста
        first_post = posts[0]
        assert "id" in first_post, "В посте должен быть ключ 'id'"
        assert "title" in first_post, "В посте должен быть ключ 'title'"
        assert "body" in first_post, "В посте должен быть ключ 'body'"
        assert "userId" in first_post, "В посте должен быть ключ 'userId'"

    @pytest.mark.parametrize(
        "endpoint, expected_status",
        [
            ("/posts/1", 200),
            ("/posts/0", 404),
            ("/posts/100", 200),
            ("/posts/101", 404),
            ("/users/1/posts", 200),
            ("/users/11/posts/1", 404),
        ],
    )
    def test_get_post_2(self, api_session, endpoint, expected_status):
        """
        Тест GET-запроса постов через 'posts' и 'users'.
        Проверяет:
        - статус-код ответа.
        """
        response = api_session.get(f"{api_session.base_url}{endpoint}")
        assert (
            response.status_code == expected_status
        ), "Actual response code does not equal expected code: {} != {}".format(
            response.status_code, expected_status
        )

    @pytest.mark.parametrize(
        "user_id, title, body",
        [
            (1, "Test Title 1", "Test Body 1"),
            (2, "Another Title", "Another Body"),
        ],
    )
    def test_create_post(self, api_session, user_id, title, body):
        """
        Тест POST-запроса для создания нового поста.
        Проверяет:
        - статус-код 201;
        - возвращаемые данные.
        """
        post_data = {"userId": user_id, "title": title, "body": body}

        response = api_session.post(f"{api_session.base_url}/posts", json=post_data)

        assert (
            response.status_code == 201
        ), f"Ожидаемый статус-код 201, получен {response.status_code}"

        created_post = response.json()

        # Проверка структуры ответа
        assert isinstance(created_post, dict), "Ответ должен быть словарем"
        assert "id" in created_post, "В ответе должен быть ключ 'id'"
        assert created_post["userId"] == user_id, "userId должен совпадать"
        assert created_post["title"] == title, "title должен совпадать"
        assert created_post["body"] == body, "body должен совпадать"

    @pytest.mark.parametrize(
        "endpoint, post_data, expected_status",
        [
            ("/posts", {"title": "foo", "body": "bar", "userId": "1"}, 201),
            ("/users/1/posts", {"title": "foo", "body": "bar"}, 201),
            ("/posts/1", {"id": 1}, 404),
        ],
    )
    def test_create_post_2(self, api_session, endpoint, post_data, expected_status):
        """
        Тест POST-запроса для создания нового поста.
        Проверяет:
        - статус-код;
        - содержит ли ресурс ID;
        - совпадают ли все поля данных.
        """
        response = api_session.post(f"{api_session.base_url}{endpoint}", json=post_data)
        assert (
            response.status_code == expected_status
        ), "Фактический код ответа не совпадает с ожидаемым кодом: {} != {}".format(
            response.status_code, expected_status
        )
        if response.status_code == 201:
            assert response.json().get("id"), "Ресурс не содержит ID!"
            # ПРИМЕЧАНИЕ: Предположим, что мы отправляем данные с правильными полями,
            # и полученные данные должны содержать все поля отправленных данных
            assert check_fields(post_data, response.json()), (
                "Полученные данные {} должны содержать"
                "все поля отправленных данных {}!".format(response.json(), post_data)
            )

    @pytest.mark.parametrize(
        "endpoint, post_data, expected_status, user_id",
        [
            ("/users/1/posts", {"title": "foo", "body": "bar"}, 201, "1"),
            ("/users/2/posts", {"title": "foo", "body": "bar"}, 201, "2"),
            ("/users/1/posts/1", {"id": 1}, 404, None),
        ],
    )
    def test_create_user_post(
        self, api_session, endpoint, post_data, expected_status, user_id
    ):
        """
        Тест POST-запроса для создания нового поста пользователя.
        Проверяет:
        - статус-код;
        - содержит ли ресурс ID;
        - совпадает ли ID.
        """
        response = api_session.post(f"{api_session.base_url}{endpoint}", json=post_data)
        assert (
            response.status_code == expected_status
        ), "Фактический код ответа не совпадает с ожидаемым кодом: {} != {}".format(
            response.status_code, expected_status
        )
        if response.status_code == 201:
            assert response.json().get("id"), "Ресурс должен содержать ID!"
            assert user_id == response.json().get("userId"), "UserId не корректный!"

    @pytest.mark.parametrize(
        "post_id, new_title, new_body, expected_status",
        [
            (1, "Updated Title", "Updated Body", 200),
            (
                999,
                "Non-existent Update",
                "Body",
                500,
            ),  # попытка обновить несуществующий пост
        ],
    )
    def test_update_post(
        self, api_session, post_id, new_title, new_body, expected_status
    ):
        """
        Тест PUT-запроса для обновления поста.
        Проверяет:
        - статус-код;
        - обновлённые данные.
        """
        update_data = {"title": new_title, "body": new_body}

        response = api_session.put(
            f"{api_session.base_url}/posts/{post_id}", json=update_data
        )

        assert (
            response.status_code == expected_status
        ), f"Ожидаемый статус-код {expected_status}, получен {response.status_code}"

        if expected_status == 200:
            updated_post = response.json()
            assert updated_post["title"] == new_title, "title должен быть обновлён"
            assert updated_post["body"] == new_body, "body должен быть обновлён"

    @pytest.mark.parametrize(
        "endpoint, post_data, expected_status",
        [
            ("/posts/1", {"title": "foo", "body": "bar", "userId": "1"}, 200),
            ("/posts/1", {"title": "foo", "body": "bar"}, 200),
            ("/posts/101", {"title": "foo", "body": "bar", "userId": "1"}, 500),
        ],
    )
    def test_update_post_2(self, api_session, endpoint, post_data, expected_status):
        """
        Тест PUT-запроса для обновления поста.
        Проверяет:
        - статус-код;
        - содержит ли ресурс ID;
        - совпадают ли все поля данных.
        """
        response = api_session.put(f"{api_session.base_url}{endpoint}", json=post_data)
        assert (
            response.status_code == expected_status
        ), "Фактический код ответа не совпадает с ожидаемым кодом: {} != {}".format(
            response.status_code, expected_status
        )
        if response.status_code == 200:
            assert response.json().get("id"), "Ресурс должен содержать ID!"
            assert check_fields(post_data, response.json()), (
                "Полученные данные {} должны содержать"
                "все поля отправленных данных {}!".format(response.json(), post_data)
            )

    @pytest.mark.parametrize(
        "post_id, expected_status",
        [
            (1, 200),
            (
                999,
                404,
            ),  # попытка удалить несуществующий пост выдаст ошибку, так как сервер вернёт код 200
        ],
    )
    def test_delete_post(self, api_session, post_id, expected_status):
        """
        Тест DELETE-запроса для удаления поста.
        Проверяет статус-код.
        """
        response = api_session.delete(f"{api_session.base_url}/posts/{post_id}")

        assert (
            response.status_code == expected_status
        ), f"Ожидаемый статус-код {expected_status}, получен {response.status_code}"

    def test_delete_post_2(self, api_session):
        """
        Тест DELETE-запроса для удаления поста.
        """
        # Создаём временный пост для удаления
        temp_post = {"title": "Temp Post", "body": "To be deleted", "userId": 1}
        create_response = api_session.post(
            f"{api_session.base_url}/posts", json=temp_post
        )
        post_id = create_response.json()["id"]

        # Удаляем пост
        delete_response = api_session.delete(f"{api_session.base_url}/posts/{post_id}")
        assert (
            delete_response.status_code == 200
        ), f"Ожидаемый статус-код 200, получен {delete_response.status_code}"

        # Проверяем, что пост больше не существует
        get_response = api_session.get(f"{api_session.base_url}/posts/{post_id}")
        assert (
            get_response.status_code == 404
        ), f"Пост с ID {post_id} всё ещё существует после удаления"

    @pytest.mark.parametrize(
        "invalid_url", ["/posts/invalid", "/posts/-1", "/nonexistent"]
    )
    def test_negative_cases(self, api_session, invalid_url):
        """
        Негативные тесты:
        - запросы к несуществующим ресурсам."""
        response = api_session.get(f"{api_session.base_url}{invalid_url}")
        assert response.status_code in [
            404,
            400,
        ], f"Ожидался статус-код 404 или 400, получен {response.status_code}"

    def test_negative_get_nonexistent_resource(self, api_session):
        """
        Негативный тест: попытка получить несуществующий ресурс.
        Проверяет, что API возвращает статус-код 404.
        """
        response = api_session.get(f"{api_session.base_url}/nonexistent-endpoint")

        assert (
            response.status_code == 404
        ), f"Ожидаемый статус-код 404 для несущего ресурса, получен {response.status_code}"
