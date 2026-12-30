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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang6_p3_b2_c9_ds6(self):
    k = random.choice([3, 4, 5])
    x_val = random.randint(3, 6) * k
    m_d = random.randint(1, 3)
    d = m_d * k
    a = random.randint(2, 5) * k
    b = random.randint(2, 5) * k
    c_val = x_val
    d_val = 2 * x_val + d
    tot = a + b + c_val + d_val
    ans = d_val // k
    kq_str = str(ans)
    noidungcauhoi = (
        'Bảng thống kê dưới đây ghi số lượng của bốn nhóm đối tượng với tổng số lượng bằng $%d$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số lượng & $%d$ & $%d$ & $x$ & $2x + %d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Nếu vẽ biểu đồ tranh với quy ước mỗi biểu tượng ứng với $%d$ đối tượng thì hàng $D$ cần vẽ bao nhiêu biểu tượng nguyên?'
    ) % (tot, a, b, d, k)
    loigiai = 'Tổng số lượng của $C$ và $D$ là: $%d - (%d + %d) = %d$.\\\\\nTa có $x + (2x + %d) = %d \\Rightarrow 3x = %d \\Rightarrow x = %d$.\\\\\nSố lượng của nhóm $D$ là: $2 \\cdot %d + %d = %d$.\\\\\nSố biểu tượng cần vẽ cho hàng $D$ là: $%d : %d = %d$. Vậy đáp án là $%d$.' % (tot, a, b, c_val + d_val, d, c_val + d_val, 3 * x_val, x_val, x_val, d, d_val, d_val, k, ans, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
