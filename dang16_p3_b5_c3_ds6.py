# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 14:45:00 2024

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

def fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang16_p3_b5_c3_ds6(self):
    configs = [
        (145, 2, 110, 3),  # 290 - 330 = -40 -> -4; wait pick non-multiple of 10!
        (142, 2, 115, 3),  # 284 - 345 = -61 -> -6,1
        (158, 2, 125, 3),  # 316 - 375 = -59 -> -5,9
        (125, 3, 112, 3),  # 375 - 336 = 39 -> 3,9
        (145, 3, 122, 3),  # 435 - 366 = 69 -> 6,9
        (185, 2, 108, 4),  # 370 - 432 = -62 -> -6,2
        (215, 2, 102, 4),  # 430 - 408 = 22 -> 2,2
    ]
    n_w, d_w, n_m, d_m = random.choice(configs)
    tot_dm = d_w * n_w + (-d_m) * n_m
    ans_dec = (Decimal(tot_dm) / Decimal(10)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    ans_str = fmt_dec(ans_dec)
    noidungcauhoi = "Một xí nghiệp mỗi ngày may $%s$ bộ quần áo nữ và $%s$ bộ quần áo nam. Khi may theo mẫu mới, chiều dài vải mỗi bộ nữ tăng $%s\\text{ dm}$ (tức $+%s\\text{ dm}$), còn chiều dài vải mỗi bộ nam giảm $%s\\text{ dm}$ (tức $-%s\\text{ dm}$). Hỏi tổng chiều dài vải dùng mỗi ngày thay đổi bao nhiêu mét (viết số âm nếu giảm, số dương nếu tăng)?" % (n_w, n_m, d_w, d_w, d_m, d_m)
    dapan = '\\shortans[0]{$%s$}\n' % ans_str
    loigiai = (
        "Tổng độ thay đổi chiều dài vải (tính theo đềximét) là:\\\\"
        "$%s \\cdot %s + (-%s) \\cdot %s = %s + (%s) = %s\\text{ (dm)}$.\\\\"
        "Đổi sang mét: $%s\\text{ dm} = %s\\text{ m}$."
        % (d_w, n_w, d_m, n_m, d_w * n_w, -d_m * n_m, tot_dm, tot_dm, ans_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
