"""task scheduler for DI-engine"""
import copy
import json
import multiprocessing
import os
import re
import pickle
import queue
import random
import string
import subprocess
import sys
import threading
import time
import traceback
from collections import deque
from typing import Callable, List, Tuple

from ditk import logging
from ruamel.yaml import YAML
from tabulate import tabulate

from .cross_platform_mp_queue import MPQueue


def parse_dict(info_dict: dict) -> List:
    """
    parse deep dict into list.
    """
    pass


def verify_k8s_pod_name(pod_name: str) -> None:
    """
    To abey the naming rule of k8s.
    """
    assert 0 < len(pod_name) < 64, 'Pod name length should be positive and smaller than 64.'
    name = [c for c in pod_name if c.islower() or c.isdigit() or c == "-"]
    assert len(name) == len(pod_name), "Only lowercase aphanumeric character or '-' is allowed in pod name."
    assert pod_name[0].isalnum(), "First character has to be character or digit."


def _run_local(command, log_file: str, end_event, directory: str = "./") -> None:
    """
    for run python in shell
    """
    pass


def _run_kubectl(command, log_file: str = None, directory: str = "./") -> None:
    """
    for run kubectl in shell
    """
    pass


def _run_kubectl_check_status(task_name: str) -> str:
    pass


def _run_kubectl_check_file(
        task_name: str, _k8s_remote_project_path: str, _dijob_project_name: str, file_name: str
) -> str:
    pass


def _run_kubectl_copy_file(
        task_name: str, _k8s_remote_project_path: str, _dijob_project_name: str, file_name: str, file_saved_path: str
) -> None:
    pass


class Task:
    """
    The atomic task unit of scheduler, which contains the necessary information for schedule a task.
    """

    def __init__(self):
        self.task_id = None
        self.hpo_id = None
        self.task_name = None
        self.defined = False
        self.running = False
        self.waiting = False
        self.finish = False
        self.success = False
        self.normal = True
        self.hyper_parameter_info = {}
        self.pid = None
        self.process = None
        self.start_time = None
        self.emit_time = None

    def define(self, task_id: int, hpo_project_name: str, hyper_parameter_info: dict) -> None:
        """config a task."""
        pass

    def write_config_file(self, task_config_template_path: str, rl_config_file_path: str) -> None:
        """write config file as a python file."""
        pass

    def generate_config_file(self, task_config_template_path: str) -> List[str]:
        """generate config file as string list."""
        pass

    def generate_extra_config(self) -> List[str]:
        """generate extra config as string list."""
        pass

    def get_report(self, return_data=None, result=None):
        """get task basic report."""
        pass


class Scheduler:
    """
    The scheduler module plays the role to schedule tasks and manage the running process.
    """

    def __init__(self):
        self._max_number_of_running_task = 2
        self._max_number_of_tasks = 10
        self.finish = False
        self.task_list = []
        self._task_waiting_queue = deque()
        # ["local", "k8s"]
        self._mode = "local"
        self._time_out = None
        self._task_config_template_path = None
        self._dijob_project_name = None
        self._dijob_file_folder = None

        self._mp_queue_input = None
        self._mp_queue_output = None

        self._k8s_dijob_yaml_file_path = None
        self._k8s_remote_project_path = None

        self.task_defined_id = []
        self.task_running_id = []
        self.task_waiting_id = []
        self.task_finished_id = []
        self.task_success_id = []
        self.task_abnormal_id = []
        self.task_reports = []
        self._last_task_defined_id = []
        self._last_task_running_id = []
        self._last_task_waiting_id = []
        self._last_task_finished_id = []
        self._last_task_success_id = []
        self._last_task_abnormal_id = []

        self._scheduler_monitor_time_interval = 3
        self.monitor_thread = None

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, exc_traceback):
        self.stop()

    def config(
            self,
            task_config_template_path: str,
            dijob_project_name: str = None,
            max_number_of_running_task: int = 2,
            max_number_of_tasks: int = 10,
            mode: str = "local",
            time_out: int = None,
            mp_queue_input: MPQueue = None,
            mp_queue_output: MPQueue = None,
            k8s_dijob_yaml_file_path: str = None,
            k8s_remote_project_path: str = None,
    ) -> None:
        """To do scheduler basic configurations."""

        self._max_number_of_running_task = max_number_of_running_task
        self._max_number_of_tasks = max_number_of_tasks
        self._task_config_template_path = task_config_template_path
        if dijob_project_name is None:
            self._dijob_project_name = "dijob-project-" + "".join(random.choice(string.digits) for _ in range(8))
        else:
            self._dijob_project_name = dijob_project_name

        if mode == "k8s":
            verify_k8s_pod_name(self._dijob_project_name)

        self._dijob_file_folder = "./" + dijob_project_name + "/"

        if not os.path.exists(self._dijob_file_folder):
            os.makedirs(self._dijob_file_folder)

        self._mode = mode

        if time_out:
            self._time_out = time_out

        if mp_queue_input:
            self._mp_queue_input = mp_queue_input
        else:
            self._mp_queue_input = MPQueue()
        if mp_queue_output:
            self._mp_queue_output = mp_queue_output
        else:
            self._mp_queue_output = MPQueue()

        if mode == "k8s":
            self._k8s_dijob_yaml_file_path = k8s_dijob_yaml_file_path
            self._k8s_remote_project_path = k8s_remote_project_path

    def get_mp_queues(self) -> Tuple[MPQueue]:
        """return scheduler multiprocessing queues."""
        if self._mp_queue_input is not None and self._mp_queue_output is not None:
            return self._mp_queue_input, self._mp_queue_output
        else:
            return None

    def run(self) -> None:
        """running process of scheduler"""
        pass

    def count_running_tasks(self) -> int:
        """counting running tasks number"""
        pass

    def load_task_result(self, rl_task: Task) -> Tuple[dict]:
        """load the result file of a task"""
        pass

    def check_task_start(self, rl_task: Task) -> None:
        """check if task has started"""
        pass

    def check_task_alive(self, rl_task) -> bool:
        """check if task is running or ended"""
        pass

    def check_task_timeout(self, rl_task: Task) -> bool:
        """check if task is timeout"""
        pass

    def check_running_tasks(self) -> None:
        """check and manage all tasks that are running"""
        pass

    def define_rl_task(self, new_samples: List[dict]) -> None:
        """Add and define new tasks to scheduler"""
        pass

    def add_defined_rl_tasks_into_waiting_list(self) -> None:
        """put defined tasks into scheduler waiting queue"""
        pass

    def check_finish(self) -> bool:
        """check if scheduler is finished"""
        pass

    def monitor_resource(self) -> bool:
        # TODO
        pass

    def monitor_real_tasks(self) -> None:
        """Scheduler monitor routine for task management"""
        pass

    def emit_task(self, task_id: int):
        """make a task to get running"""
        pass

    def cancel_task(self, task_id: int) -> None:
        """cancel a task in advance"""
        pass

    def report_status(self):
        """generate scheduler report"""
        pass

    def get_hpo_callable(self) -> Callable:
        """scheduler handler for lighttuner-hpo"""
        pass

    def stop(self):
        """stop inner scheduler"""
        pass


def scheduler_main(
    task_config_template_path,
    dijob_project_name=None,
    max_number_of_running_task=2,
    max_number_of_tasks=20,
    mode="local",
    time_out=None,
    mp_queue_input=None,
    mp_queue_output=None,
    k8s_dijob_yaml_file_path=None,
    k8s_remote_project_path=None,
    mp_queue_error=None,
):
    """inner scheduler main function"""
    pass


def monitor_scheduler_thead_main(mp_queue_error):
    """Scheduler Monitor Thread function"""
    pass


def run_scheduler(
        task_config_template_path,
        dijob_project_name=None,
        max_number_of_running_task=10,
        max_number_of_tasks=100000,
        mode="local",
        time_out=None,
        k8s_dijob_yaml_file_path=None,
        k8s_remote_project_path=None,
) -> Scheduler:
    """running scheduler in a subprocess."""
    if mode == "local":
        multiprocessing.set_start_method("spawn")

    scheduler = Scheduler()
    scheduler.config(
        task_config_template_path=task_config_template_path,
        dijob_project_name=dijob_project_name,
        max_number_of_running_task=max_number_of_running_task,
        max_number_of_tasks=max_number_of_tasks,
        mode=mode,
        time_out=time_out,
        k8s_dijob_yaml_file_path=k8s_dijob_yaml_file_path,
        k8s_remote_project_path=k8s_remote_project_path
    )

    mp_queue_input, mp_queue_output = scheduler.get_mp_queues()
    mp_queue_error = MPQueue()

    p = multiprocessing.Process(
        target=scheduler_main,
        args=(
            task_config_template_path,
            dijob_project_name,
            max_number_of_running_task,
            max_number_of_tasks,
            mode,
            time_out,
            mp_queue_input,
            mp_queue_output,
            k8s_dijob_yaml_file_path,
            k8s_remote_project_path,
            mp_queue_error,
        )
    )
    p.start()

    scheduler.monitor_thread = threading.Thread(target=monitor_scheduler_thead_main, args=(mp_queue_error, ))
    scheduler.monitor_thread.start()

    return scheduler


def run_scheduler_local(
        task_config_template_path,
        dijob_project_name=None,
        max_number_of_running_task=2,
        max_number_of_tasks=100000,
        time_out=None,
) -> Scheduler:
    """running scheduler in local mode in a subprocess."""
    return run_scheduler(
        task_config_template_path=task_config_template_path,
        dijob_project_name=dijob_project_name,
        max_number_of_running_task=max_number_of_running_task,
        max_number_of_tasks=max_number_of_tasks,
        mode="local",
        time_out=time_out,
    )


def run_scheduler_k8s(
        task_config_template_path,
        k8s_dijob_yaml_file_path,
        time_out=None,
) -> Scheduler:
    """running scheduler in k8s mode in a subprocess."""
    k8s_remote_project_path = None
    dijob_project_name = None
    max_number_of_running_task = 10000
    max_number_of_tasks = 100000

    with open(k8s_dijob_yaml_file_path, mode="r", encoding="UTF-8") as f:

        ryaml = YAML()
        ryaml_content = list(ryaml.load_all(f))

    for content in ryaml_content:
        if content["kind"] == "DIJob":
            if "projectPath" not in content["metadata"]:
                logging.error(
                    "Scheduler: k8s remote project path is not defined in yaml file, \
                        of which should be assigned in 'metadata.projectPath'."
                )
                return
            dijob_project_name = content["metadata"]["name"]
            k8s_remote_project_path = content["metadata"]["projectPath"]

    if dijob_project_name is None:
        logging.error("Scheduler: no k8s project name is assigned.")
        return
    if k8s_remote_project_path is None:
        logging.error("Scheduler: no k8s remote project path is assigned.")
        return

    return run_scheduler(
        task_config_template_path=task_config_template_path,
        dijob_project_name=dijob_project_name,
        max_number_of_running_task=max_number_of_running_task,
        max_number_of_tasks=max_number_of_tasks,
        mode="k8s",
        time_out=time_out,
        k8s_dijob_yaml_file_path=k8s_dijob_yaml_file_path,
        k8s_remote_project_path=k8s_remote_project_path
    )
