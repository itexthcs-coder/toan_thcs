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

def bt_dang18_p3_b4_c3_ds6(self):
    n1 = random.randint(5, 10)
    p1 = random.randint(12, 22)
    n2 = random.randint(3, 6)
    p2 = random.randint(15, 28)
    n3 = random.randint(4, 8)
    p3 = random.randint(10, 18)
    ans = n1 * p1 + n2 * (-p2) + n3 * p3
    noidungcauhoi = "Một xưởng thủ công ghi nhận tình hình kinh doanh trong tháng như sau: $%s$ ngày đầu mỗi ngày lãi $%s$ triệu đồng, $%s$ ngày giữa tháng mỗi ngày lỗ $%s$ triệu đồng (ghi bằng $-%s$ triệu đồng), và $%s$ ngày cuối mỗi ngày lãi $%s$ triệu đồng. Hỏi tổng lợi nhuận cả đợt của xưởng là bao nhiêu triệu đồng?" % (n1, p1, n2, p2, p2, n3, p3)
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Tổng lợi nhuận của xưởng trong đợt là:\\\\"
        "$%s \\cdot %s + %s \\cdot (-%s) + %s \\cdot %s = %s + (%s) + %s = %s$ (triệu đồng)."
        % (n1, p1, n2, p2, n3, p3, n1 * p1, -n2 * p2, n3 * p3, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
