import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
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
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang6_p1_b1_c9_ds6(self):
    c1 = random.randint(2, 6)
    c2 = random.randint(2, 6)
    while c2 == c1:
        c2 = random.randint(2, 6)
    marks1 = '/' * c1
    marks2 = '/' * c2
    tot = c1 + c2
    noidungcauhoi = (
        'Trong một thí nghiệm toán học, kết quả hai trạng thái $A$ và $B$ được ghi lại bằng vạch kiểm đếm (mỗi gạch $/$ ứng với $1$ lần xuất hiện) như bảng sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|}\n'
        '\\hline\n'
        'Trạng thái $A$ & %s \\\\\n'
        '\\hline\n'
        'Trạng thái $B$ & %s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Hỏi tổng số lần thực hiện thí nghiệm là bao nhiêu và trạng thái $A$ xuất hiện mấy lần?'
    ) % (marks1, marks2)
    da = 'Tổng cộng $%d$ lần; trạng thái $A$ xuất hiện $%d$ lần' % (tot, c1)
    ds = [
        'Tổng cộng $%d$ lần; trạng thái $A$ xuất hiện $%d$ lần' % (tot, c2),
        'Tổng cộng $%d$ lần; trạng thái $A$ xuất hiện $%d$ lần' % (tot + 1, c1),
        'Tổng cộng $%d$ lần; trạng thái $A$ xuất hiện $%d$ lần' % (max(c1, c2), c1 + 1),
    ]
    loigiai = ('Đếm số vạch gạch ở mỗi dòng: trạng thái $A$ có $%d$ vạch (tức $%d$ lần), trạng thái $B$ có $%d$ vạch (tức $%d$ lần). Vậy tổng số lần thực hiện là $%d + %d = %d$ (lần).' % (c1, c1, c2, c2, c1, c2, tot))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
