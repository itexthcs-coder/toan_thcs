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

def bt_dang19_p3_b4_c3_ds6(self):
    h0 = random.randint(120, 260)
    m1 = random.randint(6, 12)
    v1 = random.randint(18, 32)
    m2 = random.randint(4, 8)
    v2 = random.randint(12, 22)
    ans = -h0 + m1 * (-v1) + m2 * v2
    while ans < -999 or ans >= 0:
        h0 = 150
        m1 = 8
        v1 = 20
        ans = -h0 + m1 * (-v1) + m2 * v2
    noidungcauhoi = "Một tàu thăm dò đáy biển xuất phát từ độ cao $-%s\\text{ m}$ so với mực nước biển. Trong $%s$ phút đầu, mỗi phút độ cao thay đổi $-%s\\text{ m}$. Sau đó trong $%s$ phút tiếp theo, mỗi phút độ cao thay đổi $+%s\\text{ m}$. Hỏi sau hành trình đó, tàu thăm dò đang ở độ cao bao nhiêu mét?" % (h0, m1, v1, m2, v2)
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Độ cao mới của tàu thăm dò là:\\\\"
        "$(-%s) + %s \\cdot (-%s) + %s \\cdot %s = -%s - %s + %s = %s\\text{ (m)}$."
        % (h0, m1, v1, m2, v2, h0, m1 * v1, m2 * v2, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
