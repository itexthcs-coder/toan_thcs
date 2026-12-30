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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang13_p4_b1_c9_ds6(self):
    pool = [6, 8, 9, 10, 12, 14, 15, 16, 18, 20]
    picked = random.sample(pool, 5)
    div_counts = [len([d for d in range(1, n + 1) if n % d == 0]) for n in picked]
    mx = max(div_counts)
    mx_nums = [picked[i] for i in range(5) if div_counts[i] == mx]
    noidungcauhoi = (
        'Cho tập hợp năm số tự nhiên: $%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy thu thập dữ liệu về số lượng ước tự nhiên của từng số trên và lập bảng thống kê tương ứng.\n'
        '\\item Số nào có nhiều ước tự nhiên nhất và tổng số ước của cả năm số trên là bao nhiêu?\n'
        '\\end{enumEX}'
    ) % ('; '.join(str(x) for x in picked))
    details = '\\\\\n'.join('- Các ước của $%d$ gồm %s (có $%d$ ước);' % (picked[i], ', '.join(str(d) for d in range(1, picked[i] + 1) if picked[i] % d == 0), div_counts[i]) for i in range(5))
    row_h = ' & '.join('$%d$' % x for x in picked)
    row_v = ' & '.join('$%d$' % c for c in div_counts)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm các ước tự nhiên của từng số:\\\\\n%s\\\\\n'
        'Bảng thống kê số lượng ước:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|}\n'
        '\\hline\n'
        'Số tự nhiên & %s \\\\\n'
        '\\hline\n'
        'Số lượng ước & %s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Số có nhiều ước nhất là: %s (có $%d$ ước).\\\\\n'
        'Tổng số ước của cả năm số là: $%s = %d$.\n'
        '\\end{enumEX}'
    ) % (details, row_h, row_v, ', '.join('$%d$' % v for v in mx_nums), mx, ' + '.join(str(c) for c in div_counts), sum(div_counts))
    return _p4_wrap(noidungcauhoi, loigiai)
