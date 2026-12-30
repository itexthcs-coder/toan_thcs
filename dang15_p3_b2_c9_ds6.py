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


def bt_dang15_p3_b2_c9_ds6(self):
    k = random.choice([2, 3, 4])
    n1 = random.randint(3, 5)
    a = n1 * k
    b = 2 * a
    m_d = random.choice([1, 2])
    d_diff = m_d * k
    c = b - d_diff
    for delta_m in [1, 2, 3, 4]:
        e_diff_cand = (m_d + delta_m) * k
        if (6 * a + e_diff_cand - d_diff) % 4 == 0:
            e_diff = e_diff_cand
            break
    d = a + e_diff
    tot = a + b + c + d
    avg = tot // 4
    ans = c // k
    kq_str = str(ans)
    noidungcauhoi = (
        'Bảng thống kê số lượng của bốn nhóm $A, B, C, D$ có trung bình cộng bằng $%d$. Biết số lượng của $B$ gấp $2$ lần $A$, số lượng của $C$ kém $B$ đúng $%d$ đơn vị và số lượng của $D$ nhiều hơn $A$ đúng $%d$ đơn vị. '
        'Khi biểu diễn bảng thống kê bằng biểu đồ tranh với quy ước mỗi biểu tượng ứng với $%d$ đơn vị, hàng của nhóm $C$ cần vẽ bao nhiêu biểu tượng nguyên?'
    ) % (avg, d_diff, e_diff, k)
    loigiai = 'Tổng số lượng của cả bốn nhóm là: $4 \\cdot %d = %d$.\\\\\nGọi số lượng của $A$ là $y$, khi đó $B = 2y$, $C = 2y - %d$, $D = y + %d$.\\\\\nTa có $y + 2y + (2y - %d) + (y + %d) = %d \\Rightarrow 6y + %d = %d \\Rightarrow 6y = %d \\Rightarrow y = %d$.\\\\\nVậy $A = %d, B = %d$ và $C = %d - %d = %d$.\\\\\nSố biểu tượng nguyên cho hàng $C$ là: $%d : %d = %d$. Vậy đáp án là $%d$.' % (avg, tot, d_diff, e_diff, d_diff, e_diff, tot, e_diff - d_diff, tot, 6 * a, a, a, b, b, d_diff, c, c, k, ans, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
