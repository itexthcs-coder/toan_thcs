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

def bt_dang17_p3_b5_c3_ds6(self):
    n_tot = random.choice([150, 200, 240])
    p_ok = random.choice([40, 50])
    p_bad = random.choice([10, 15, 20])
    n_bad = random.randint(5, 16)
    n_ok = n_tot - n_bad
    salary = n_ok * p_ok + n_bad * (-p_bad)
    ans = n_bad
    noidungcauhoi = "Tại một xưởng sản xuất, mỗi sản phẩm đạt chuẩn được trả công $+%s$ nghìn đồng, mỗi sản phẩm không đạt chuẩn bị phạt $-%s$ nghìn đồng. Trong tháng, một công nhân làm được tất cả $%s$ sản phẩm (gồm cả đạt và không đạt chuẩn) và thực lĩnh $%s$ nghìn đồng. Hỏi người công nhân đó đã làm ra bao nhiêu sản phẩm không đạt chuẩn?" % (p_ok, p_bad, n_tot, salary)
    dapan = '\\shortans[0]{$%s$}\n' % ans
    max_s = n_tot * p_ok
    lost = max_s - salary
    per_err = p_ok + p_bad
    loigiai = (
        "Nếu cả $%s$ sản phẩm đều đạt chuẩn thì tiền lương sẽ là $%s \\cdot %s = %s$ (nghìn đồng).\\\\"
        "Mỗi khi có $1$ sản phẩm không đạt chuẩn thay cho đạt chuẩn, tiền lương bị hụt đi $%s - (-%s) = %s$ (nghìn đồng).\\\\"
        "Số tiền lương bị hụt là $%s - %s = %s$ (nghìn đồng).\\\\"
        "Vậy số sản phẩm không đạt chuẩn là: $%s : %s = %s$ (sản phẩm)."
        % (n_tot, n_tot, p_ok, max_s,
           p_ok, p_bad, per_err,
           max_s, salary, lost, lost, per_err, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
