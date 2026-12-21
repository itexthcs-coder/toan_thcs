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

def bt_dang16_p2_b5_c3_ds6(self):
    p_ok = random.choice([40, 50, 60])
    p_bad = random.choice([10, 15, 20])
    n_ok = random.randint(180, 260)
    n_bad = random.randint(6, 15)
    bonus = n_ok * p_ok
    fine = n_bad * (-p_bad)
    salary = bonus + fine

    noidungcauhoi = "Công nhân của một xưởng sản xuất được hưởng lương theo sản phẩm như sau: làm ra một sản phẩm đạt chất lượng được $+%s$ nghìn đồng, làm ra một sản phẩm không đạt chất lượng bị phạt $-%s$ nghìn đồng. Trong tháng, một công nhân làm được $%s$ sản phẩm đạt chất lượng và $%s$ sản phẩm không đạt chất lượng." % (p_ok, p_bad, n_ok, n_bad)
    list_nb = [
        ("\\True Số tiền thưởng cho $%s$ sản phẩm đạt chất lượng là $%s$ nghìn đồng" % (n_ok, bonus),
         "Ta có $%s \\cdot %s = %s$ (nghìn đồng)." % (n_ok, p_ok, bonus)),
        ("Số tiền bị phạt do $%s$ sản phẩm không đạt chất lượng được biểu diễn là $+%s$ nghìn đồng" % (n_bad, n_bad * p_bad),
         "Sai vì tiền phạt biểu diễn bằng số âm: $%s \\cdot (-%s) = %s$ (nghìn đồng)." % (n_bad, p_bad, fine))
    ]
    list_th = [
        ("\\True Số tiền thực lĩnh của công nhân đó trong tháng là $%s$ nghìn đồng" % salary,
         "Lương thực lĩnh là: $%s \\cdot %s + %s \\cdot (-%s) = %s + (%s) = %s$ (nghìn đồng)." % (n_ok, p_ok, n_bad, p_bad, bonus, fine, salary)),
        ("Số tiền thực lĩnh của công nhân đó là $%s$ nghìn đồng" % (bonus + n_bad * p_bad),
         "Sai vì phải trừ tiền phạt sản phẩm lỗi, kết quả đúng là $%s$ nghìn đồng." % salary)
    ]
    list_vd = [
        ("\\True Số tiền công nhân bị hụt đi do sản phẩm không đạt chất lượng là $%s$ nghìn đồng" % (-fine),
         "Số tiền phạt cho $%s$ sản phẩm lỗi là $%s \\cdot %s = %s$ (nghìn đồng)." % (n_bad, n_bad, p_bad, -fine)),
        ("Mỗi sản phẩm không đạt chất lượng làm công nhân chỉ mất $%s$ nghìn đồng so với làm đạt chất lượng" % p_bad,
         "Sai vì so với làm đạt ($+%s$ nghìn) thì làm lỗi ($-%s$ nghìn) mất $%s - (-%s) = %s$ nghìn đồng." % (p_ok, p_bad, p_ok, p_bad, p_ok + p_bad))
    ]
    list_vdc = [
        ("\\True Để tiền phạt $%s$ sản phẩm lỗi được bù đắp vừa hết không âm, cần có tối thiểu một số nguyên sản phẩm đạt chuẩn sao cho $k \\cdot %s \\ge %s$" % (n_bad, p_ok, -fine),
         "Tổng tiền thưởng $k \\cdot %s$ phải lớn hơn hoặc bằng tiền phạt $%s$." % (p_ok, -fine)),
        ("Nếu tất cả sản phẩm làm ra đều đạt chuẩn, tiền lương cao hơn thực tế đúng $%s$ nghìn đồng" % (-fine),
         "Sai vì nếu $%s$ sản phẩm lỗi trở thành đạt chuẩn thì lương tăng thêm $%s \\cdot (%s + %s) = %s$ nghìn đồng." % (n_bad, n_bad, p_ok, p_bad, n_bad * (p_ok + p_bad)))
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
