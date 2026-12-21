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

def bt_dang19_p2_b5_c3_ds6(self):
    n_share = random.choice([4, 5, 6])
    # Total yearly profit must be negative and divisible by n_share and by 12 -> multiple of lcm(n_share, 12)
    lcm_v = 12 if n_share in (4, 6) else 60
    unit = -random.choice([1, 2])
    tot_year = lcm_v * unit
    q1 = -random.randint(25, 45)
    q2 = random.randint(15, 35)
    q3 = -random.randint(20, 40)
    q4 = tot_year - (q1 + q2 + q3)
    per_month = tot_year // 12
    per_share = tot_year // n_share

    noidungcauhoi = "Một nhóm kinh doanh gồm $%s$ thành viên chia đều lợi nhuận cuối năm. Kết quả kinh doanh trong $4$ quý của năm (số dương là lãi, số âm là lỗ, đơn vị: triệu đồng) lần lượt là: Quý I: $%s$; Quý II: $+%s$; Quý III: $%s$; Quý IV: $%s$." % (n_share, q1, q2, q3, fmt_p(q4) if q4 < 0 else ("+%s" % q4))
    list_nb = [
        ("\\True Tổng kết cả năm, nhóm kinh doanh đạt kết quả $%s$ triệu đồng (tức lỗ $%s$ triệu đồng)" % (tot_year, -tot_year),
         "Ta có $(%s) + %s + (%s) + %s = %s$ (triệu đồng)." % (q1, q2, q3, fmt_p(q4), tot_year)),
        ("Tổng kết cả năm, nhóm kinh doanh có lãi $%s$ triệu đồng" % (-tot_year),
         "Sai vì tổng cả $4$ quý là $%s < 0$ nên bị lỗ." % tot_year)
    ]
    list_th = [
        ("\\True Trung bình mỗi tháng trong năm ($12$ tháng), nhóm ghi nhận mức lợi nhuận là $%s$ triệu đồng" % per_month,
         "Lấy tổng cả năm chia cho $12$: $(%s) : 12 = %s$ (triệu đồng)." % (tot_year, per_month)),
        ("Trung bình mỗi quý nhóm lãi $+%s$ triệu đồng" % (-tot_year // 4),
         "Sai vì tổng năm âm nên trung bình mỗi quý bằng $(%s) : 4 = %s$ triệu đồng." % (tot_year, tot_year // 4))
    ]
    list_vd = [
        ("\\True Chia đều cho $%s$ thành viên, mỗi thành viên nhận phần kết quả là $%s$ triệu đồng" % (n_share, per_share),
         "Thực hiện phép chia số nguyên: $(%s) : %s = %s$ (triệu đồng)." % (tot_year, n_share, per_share)),
        ("Mỗi thành viên nhận về số tiền lãi là $+%s$ triệu đồng" % (-per_share),
         "Sai vì mỗi người chịu phần lỗ là $%s$ triệu đồng." % per_share)
    ]
    list_vdc = [
        ("\\True Hiệu giữa kết quả Quý II và Quý I là $%s$ triệu đồng" % (q2 - q1),
         "Ta có $%s - (%s) = %s$ (triệu đồng)." % (q2, q1, q2 - q1)),
        ("Số $%s$ không chia hết cho số thành viên $%s$" % (tot_year, n_share),
         "Sai vì $(%s) = %s \\cdot (%s)$ chia hết cho $%s$." % (tot_year, n_share, per_share, n_share))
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
