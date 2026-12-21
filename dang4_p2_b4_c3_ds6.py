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

def bt_dang4_p2_b4_c3_ds6(self):
    k_neg = random.choice([3, 4, 5, 6])
    k_pos = random.randint(3, 8)
    total = k_neg + k_pos
    is_even_neg = (k_neg % 2 == 0)
    is_even_tot = (total % 2 == 0)

    noidungcauhoi = "Xét tích $P$ gồm $%s$ thừa số nguyên khác $0$, trong đó có đúng $%s$ thừa số nguyên âm và $%s$ thừa số nguyên dương." % (total, k_neg, k_pos)
    list_nb = [
        ("\\True Tích $P$ mang dấu %s" % ("dương" if is_even_neg else "âm"),
         "Vì tích có $%s$ thừa số âm (%s) và các thừa số khác dương nên $P$ mang dấu %s." % (k_neg, "số chẵn" if is_even_neg else "số lẻ", "dương" if is_even_neg else "âm")),
        ("Tích $P$ mang dấu %s" % ("âm" if is_even_neg else "dương"),
         "Sai vì số thừa số âm là $%s$ (%s)." % (k_neg, "chẵn" if is_even_neg else "lẻ"))
    ]
    list_th = [
        ("\\True Nếu nhân thêm một thừa số $-1$ vào tích $P$ thì kết quả mới mang dấu %s" % ("âm" if is_even_neg else "dương"),
         "Khi nhân thêm thừa số $-1$, tích mới đổi dấu thành %s." % ("âm" if is_even_neg else "dương")),
        ("Nếu nhân thêm hai số nguyên dương vào $P$ thì dấu của tích thay đổi",
         "Sai vì nhân thêm số nguyên dương không làm thay đổi số lượng thừa số âm nên dấu không đổi.")
    ]
    list_vd = [
        ("\\True Nếu đổi dấu tất cả $%s$ thừa số của $P$ thì tích mới có %s thừa số âm" % (total, k_pos),
         "Khi đổi dấu tất cả các thừa số, $%s$ số âm thành số dương và $%s$ số dương thành số âm." % (k_neg, k_pos)),
        ("Khi đổi dấu tất cả $%s$ thừa số của $P$, dấu của $P$ luôn không thay đổi" % total if not is_even_tot else "Khi đổi dấu tất cả $%s$ thừa số của $P$, $P$ luôn đổi dấu" % total,
         "Sai vì tổng số thừa số là $%s$ (%s) nên sau khi đổi dấu tất cả các thừa số, tích mới %s." % (total, "lẻ" if not is_even_tot else "chẵn", "đổi dấu" if not is_even_tot else "không đổi dấu"))
    ]
    list_vdc = [
        ("\\True Nếu thay một thừa số dương trong $P$ bằng số $0$ thì tích bằng $0$",
         "Tích có chứa thừa số $0$ luôn bằng $0$."),
        ("Nếu đổi dấu hai thừa số âm bất kì trong $P$ thành số dương thì tích $P$ bị đổi dấu",
         "Sai vì bớt đi $2$ thừa số âm không làm thay đổi tính chẵn lẻ của số thừa số âm, nên dấu của $P$ giữ nguyên.")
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
