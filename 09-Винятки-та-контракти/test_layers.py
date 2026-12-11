import pytest

from layers import (BatchError, NotFoundError, Repository, ServiceError,
                    UserNotFoundError, UserService, process_all)


@pytest.fixture
def service():
    return UserService(Repository({1: "Ія", 2: "Іван"}))


def test_repository_returns_records_and_raises_not_found():
    repo = Repository({1: "Ія"})
    assert repo.get(1) == "Ія"
    with pytest.raises(NotFoundError) as info:
        repo.get(99)
    assert info.value.entity_id == 99


def test_service_returns_existing_user(service):
    assert service.get_user(2) == "Іван"


def test_service_translates_error_and_keeps_chain(service):
    with pytest.raises(UserNotFoundError) as info:
        service.get_user(99)
    assert info.value.user_id == 99
    assert isinstance(info.value.__cause__, NotFoundError)
    assert info.value.__cause__.entity_id == 99


def test_process_all_returns_results_without_errors():
    assert process_all([1, 2, 3], lambda x: x * 2) == [2, 4, 6]
    assert process_all([], str) == []


def test_process_all_handles_everything_then_raises():
    seen = []

    def work(x):
        seen.append(x)
        return 10 // x

    with pytest.raises(BatchError) as info:
        process_all([1, 0, 5, 0], work)
    assert seen == [1, 0, 5, 0]
    assert info.value.items == [0, 0]
    assert all(isinstance(e, ZeroDivisionError) for e in info.value.errors)


def test_batch_error_with_service_errors(service):
    with pytest.raises(BatchError) as info:
        process_all([1, 7, 2, 8], service.get_user)
    assert [e.user_id for e in info.value.errors] == [7, 8]


def test_common_base_class():
    for error in (NotFoundError, UserNotFoundError, BatchError):
        assert issubclass(error, ServiceError)


def test_keyboard_interrupt_is_not_swallowed():
    def stop(_):
        raise KeyboardInterrupt

    with pytest.raises(KeyboardInterrupt):
        process_all([1], stop)
