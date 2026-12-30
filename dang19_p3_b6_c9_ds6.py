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
def bt_dang19_p3_b6_c9_ds6(self):
    while True:
        n1, n2, n3, n4 = [random.randint(8, 12) for _ in range(4)]
        n_tot = n1 + n2 + n3 + n4
        target_pct = random.choice([75, 80, 85, 90])
        if (n_tot * target_pct) % 100 != 0:
            continue
        k_tot = (n_tot * target_pct) // 100
        k1 = random.randint(5, n1)
        k2 = random.randint(5, n2)
        k3 = random.randint(5, n3)
        k4 = k_tot - (k1 + k2 + k3)
        if 3 <= k4 <= n4:
            break
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\nTổ & Tổ $1$ & Tổ $2$ & Tổ $3$ & Tổ $4$ \\\\\n\\hline\nSố học sinh & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n\\hline\nSố bạn thành công & $%d$ & $%d$ & $%d$ & $?$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (n1, n2, n3, n4, k1, k2, k3)
    noidungcauhoi = (
        'Trong giờ thực hành Khoa học tự nhiên, cả bốn tổ của lớp 6A tiến hành phép đo (số liệu cho ở bảng dưới, còn thiếu số bạn thành công của Tổ $4$):\\\\\n%s\n'
        'Để xác suất thực nghiệm của sự kiện “Học sinh thực hiện phép đo thành công” trên toàn lớp đạt đúng $%d\\%%$ thì Tổ $4$ cần có bao nhiêu học sinh thực hiện thành công?'
    ) % (tbl, target_pct)
    loigiai = (
        'Tổng số học sinh cả bốn tổ là: $%d + %d + %d + %d = %d$ (học sinh).\\\\\n'
        'Số học sinh cả lớp cần thực hiện thành công là: $%d \\cdot %d\\%% = %d$ (học sinh).\\\\\n'
        'Số học sinh thành công của Tổ $4$ là: $%d - (%d + %d + %d) = %d$ (học sinh).'
    ) % (n1, n2, n3, n4, n_tot, n_tot, target_pct, k_tot, k_tot, k1, k2, k3, k4)
    return _p3_wrap(noidungcauhoi, str(k4), loigiai)
