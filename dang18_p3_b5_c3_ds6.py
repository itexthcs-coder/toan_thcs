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

def bt_dang18_p3_b5_c3_ds6(self):
    k = random.choice([4, 5, 6, 8])
    per_mem = random.choice([-18, -15, -12, -9, -7, 8, 12, 14, 16])
    tot = k * per_mem
    q1 = -random.randint(25, 50)
    q2 = random.randint(15, 40)
    q3 = -random.randint(18, 35)
    q4 = tot - (q1 + q2 + q3)
    ans = per_mem
    noidungcauhoi = "Một nhóm gồm $%s$ thành viên cùng kinh doanh và chia đều tổng lợi nhuận cả năm (số dương là lãi, số âm là lỗ, đơn vị: triệu đồng). Kết quả bốn quý lần lượt là: Quý I: $%s$; Quý II: $+%s$; Quý III: $%s$; Quý IV: $%s$. Hỏi phần kết quả của mỗi thành viên là bao nhiêu triệu đồng?" % (k, q1, q2, q3, (("+%s" % q4) if q4 >= 0 else str(q4)))
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Tổng kết quả kinh doanh cả năm của nhóm là:\\\\"
        "$(%s) + %s + (%s) + %s = %s$ (triệu đồng).\\\\"
        "Chia đều cho $%s$ thành viên: $%s : %s = %s$ (triệu đồng)."
        % (q1, q2, q3, fmt_p(q4), tot, k, fmt_p(tot), k, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
