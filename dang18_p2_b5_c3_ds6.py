# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 14:15:00 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from collections import Counter
from random import sample

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def bt_dang18_p2_b5_c3_ds6(self):
    h = random.choice([4, 5, 6])
    rate = random.choice([3, 4, 5])
    t1 = random.randint(6, 12)
    delta = -h * rate
    t2 = t1 + delta
    noidungcauhoi = "Trong một thí nghiệm làm lạnh, nhiệt độ ban đầu trong buồng đo là $%s^\\circ\\text{C}$. Sau $%s$ giờ làm lạnh đều đặn, nhiệt độ đo được là $%s^\\circ\\text{C}$." % (t1, h, t2)
    list_nb = [
        ("\\True Tổng độ biến thiên nhiệt độ sau $%s$ giờ là $%s - %s = %s^\\circ\\text{C}$" % (h, t2, t1, delta),
         "Lấy nhiệt độ lúc sau trừ nhiệt độ lúc đầu: $(%s) - %s = %s^\\circ\\text{C}$." % (t2, t1, delta)),
        ("Nhiệt độ trong buồng đã tăng lên $%s^\\circ\\text{C}$" % (-delta),
         "Sai vì nhiệt độ giảm từ $%s^\\circ\\text{C}$ xuống $%s^\\circ\\text{C}$." % (t1, t2))
    ]
    list_th = [
        ("\\True Trung bình mỗi giờ nhiệt độ thay đổi một lượng là $(%s) : %s = -%s^\\circ\\text{C}$" % (delta, h, rate),
         "Chia tổng độ biến thiên cho thời gian: $(%s) : %s = -%s^\\circ\\text{C}$." % (delta, h, rate)),
        ("Trung bình mỗi giờ nhiệt độ giảm đi $%s^\\circ\\text{C}$" % (rate + 2),
         "Sai vì mỗi giờ giảm $%s^\\circ\\text{C}$." % rate)
    ]
    list_vd = [
        ("\\True Nếu tiếp tục giữ tốc độ này thêm $2$ giờ nữa, nhiệt độ buồng đo đạt $%s^\\circ\\text{C}$" % (t2 - 2 * rate),
         "Sau $2$ giờ nữa nhiệt độ là $(%s) + 2 \\cdot (-%s) = %s^\\circ\\text{C}$." % (t2, rate, t2 - 2 * rate)),
        ("Nhiệt độ sau $2$ giờ kể từ lúc bắt đầu là $0^\\circ\\text{C}$" if t1 - 2 * rate != 0 else "Nhiệt độ sau $1$ giờ kể từ lúc bắt đầu là $0^\\circ\\text{C}$",
         "Sai vì tốc độ giảm là $%s^\\circ\\text{C}$/giờ." % rate)
    ]
    list_vdc = [
        ("\\True Nếu mục tiêu hạ từ $%s^\\circ\\text{C}$ xuống $-%s^\\circ\\text{C}$ thì cần tổng cộng $%s$ giờ" % (t1, rate * 8 - t1, 8) if rate * 8 > t1 else "\\True Mức giảm nhiệt độ mỗi giờ là một ước âm của $%s$" % delta,
         "Kiểm tra bằng phép nhân/chia số nguyên thấy khẳng định đúng."),
        ("Để nhiệt độ thay đổi thêm $-%s^\\circ\\text{C}$ nữa, buồng đo cần chạy thêm $%s$ giờ" % (3 * rate, 5),
         "Sai vì $(-%s) : (-%s) = 3$ giờ, không phải $5$ giờ." % (3 * rate, rate))
    ]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        c_nb = random.choice(list_nb)
        c_th = random.choice(list_th)
        c_vd = random.choice(list_vd)
        c_vdc = random.choice(list_vdc)
        answers = [c_nb[0], c_th[0], c_vd[0], c_vdc[0]]
        if 1 <= count_true_answers(answers) <= 3:
            break

    solutions = [c_nb[1], c_th[1], c_vd[1], c_vdc[1]]
    combined = list(zip(answers, solutions))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(shuffled_answers[0]) + '}\n'
        '{' + str(shuffled_answers[1]) + '}\n'
        '{' + str(shuffled_answers[2]) + '}\n'
        '{' + str(shuffled_answers[3]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(shuffled_solutions[0]) + '\n'
        '\\item ' + str(shuffled_solutions[1]) + '\n'
        '\\item ' + str(shuffled_solutions[2]) + '\n'
        '\\item ' + str(shuffled_solutions[3]) + '\n'
        '\\end{enumEX}\n'
        '} \n'
        '\\end{ex}\n'
        '\\end{minipage} \n\n'
    )
    return content
