# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 13:10:00 2024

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

def bt_dang20_p3_b4_c3_ds6(self):
    n_q = random.choice([20, 25, 30])
    d1 = random.choice([4, 5])
    d2 = random.choice([1, 2])
    k1 = random.randint(11, n_q - 3)
    k2 = n_q - k1
    s_tot = k1 * d1 + k2 * (-d2)
    ans = k1
    noidungcauhoi = "Trong một cuộc thi trắc nghiệm gồm $%s$ câu hỏi, thí sinh phải trả lời toàn bộ các câu theo quy tắc: mỗi câu đúng được $+%s$ điểm, mỗi câu sai bị tính $-%s$ điểm. Bạn Hà đạt tổng cộng $%s$ điểm. Hỏi bạn Hà đã trả lời đúng bao nhiêu câu?" % (n_q, d1, d2, s_tot)
    dapan = '\\shortans[0]{$%s$}\n' % ans
    max_s = n_q * d1
    lost = max_s - s_tot
    per_err = d1 + d2
    loigiai = (
        "Giả sử bạn Hà trả lời đúng cả $%s$ câu thì số điểm tối đa đạt được là $%s \\cdot %s = %s$ (điểm).\\\\"
        "Mỗi khi $1$ câu đúng bị đổi thành $1$ câu sai, số điểm bị hụt đi là $%s - (-%s) = %s$ (điểm).\\\\"
        "Số điểm bị hụt so với điểm tối đa là $%s - %s = %s$ (điểm), tương ứng với số câu trả lời sai là $%s : %s = %s$ (câu).\\\\"
        "Vậy số câu bạn Hà trả lời đúng là: $%s - %s = %s$ (câu)."
        % (n_q, n_q, d1, max_s,
           d1, d2, per_err,
           max_s, fmt_p(s_tot), lost, lost, per_err, k2,
           n_q, k2, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
