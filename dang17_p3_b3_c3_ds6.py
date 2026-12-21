# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 11:45:00 2024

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

def bt_dang17_p3_b3_c3_ds6(self):
    # Initial myopia: -1.5, -1.75 etc. Better keep tenths so delta with brackets is clean and <= 4 chars!
    init_d = Decimal(random.choice(['-1.5', '-1.8', '-2.2', '-2.5', '-3.0']))
    inc_d = Decimal(random.choice(['0.5', '0.6', '0.8']))
    corr_d = Decimal(random.choice(['0.2', '0.3', '0.4']))
    # End dioptre = init_d - (inc_d - corr_d)
    end_d = (init_d - (inc_d - corr_d)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    ans_str = fmt_dec(end_d)
    noidungcauhoi = "Quy ước số âm biểu thị độ cận thị và số dương biểu thị độ viễn thị (đơn vị: dioptre). Năm trước bạn Nam đeo kính có độ $%s$ dioptre. Năm nay độ kính của bạn thay đổi một lượng bằng $-(%s - %s)$ dioptre. Hỏi hiện tại độ kính của bạn Nam là bao nhiêu dioptre?" % (fmt_dec(init_d), fmt_dec(inc_d), fmt_dec(corr_d))
    dapan = '\\shortans[0]{$%s$}\n' % ans_str
    net_delta = (-(inc_d - corr_d)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    loigiai = (
        "Áp dụng quy tắc dấu ngoặc cho phép tính độ kính hiện tại:\\\\"
        "$%s - (%s - %s) = %s - %s + %s = %s + (%s) = %s$ (dioptre)."
        % (fmt_dec(init_d), fmt_dec(inc_d), fmt_dec(corr_d),
           fmt_dec(init_d), fmt_dec(inc_d), fmt_dec(corr_d),
           fmt_dec(init_d), fmt_dec(net_delta), ans_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
