# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 12:40:00 2024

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

def bt_dang18_p2_b4_c3_ds6(self):
    t0 = random.randint(8, 16)
    r = random.choice([3, 4, 5])
    h1 = random.randint(4, 6)
    h2 = random.randint(3, 5)
    t1 = t0 + h1 * (-r)
    t2 = t1 + h2 * (-r)
    noidungcauhoi = "Một kho cấp đông thực phẩm đang ở nhiệt độ $%s^\\circ\\text{C}$. Khi bật máy làm lạnh, cứ mỗi giờ nhiệt độ trong kho thay đổi $-%s^\\circ\\text{C}$ (giảm $%s^\\circ\\text{C}$)." % (t0, r, r)
    list_nb = [
        ("\\True Sau $%s$ giờ đầu tiên, nhiệt độ trong kho thay đổi một lượng là $%s \\cdot (-%s) = %s^\\circ\\text{C}$" % (h1, h1, r, h1 * (-r)),
         "Mỗi giờ thay đổi $-%s^\\circ\\text{C}$, sau $%s$ giờ thay đổi $%s \\cdot (-%s) = %s^\\circ\\text{C}$." % (r, h1, h1, r, h1 * (-r))),
        ("Sau $%s$ giờ đầu tiên, nhiệt độ giảm đi $%s^\\circ\\text{C}$" % (h1, h1 + r),
         "Sai vì nhiệt độ giảm đi $%s \\cdot %s = %s^\\circ\\text{C}$." % (h1, r, h1 * r))
    ]
    list_th = [
        ("\\True Nhiệt độ trong kho sau $%s$ giờ bật máy là $%s^\\circ\\text{C}$" % (h1, t1),
         "Ta có $%s + %s \\cdot (-%s) = %s + (%s) = %s^\\circ\\text{C}$." % (t0, h1, r, t0, h1 * (-r), t1)),
        ("Nhiệt độ trong kho sau $%s$ giờ bật máy vẫn lớn hơn $0^\\circ\\text{C}$" % h1,
         "Sai vì $%s < 0$." % t1)
    ]
    list_vd = [
        ("\\True Sau tổng cộng $%s$ giờ bật máy liên tục, nhiệt độ trong kho đạt $%s^\\circ\\text{C}$" % (h1 + h2, t2),
         "Nhiệt độ sau $%s$ giờ là $%s + %s \\cdot (-%s) = %s^\\circ\\text{C}$." % (h1 + h2, t0, h1 + h2, r, t2)),
        ("Nhiệt độ trong kho sau $%s$ giờ là $%s^\\circ\\text{C}$" % (h1 + h2, t2 + 2 * r),
         "Sai vì nhiệt độ đúng là $%s^\\circ\\text{C}$." % t2)
    ]
    list_vdc = [
        ("\\True Nhiệt độ ban đầu cao hơn nhiệt độ sau $%s$ giờ là $%s^\\circ\\text{C}$" % (h1 + h2, t0 - t2),
         "Độ chênh lệch là $%s - (%s) = %s^\\circ\\text{C}$." % (t0, t2, t0 - t2)),
        ("Để nhiệt độ trong kho giảm thêm đúng $12^\\circ\\text{C}$, máy phải chạy thêm đúng $%s$ giờ nữa" % (12 // r + 2 if 12 % r == 0 else 5),
         "Sai vì mỗi giờ giảm $%s^\\circ\\text{C}$ nên lượng giảm thực tế khác $12^\\circ\\text{C}$." % r)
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
