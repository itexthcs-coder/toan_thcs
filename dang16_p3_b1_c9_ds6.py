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


def bt_dang16_p3_b1_c9_ds6(self):
    days = ['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu']
    lows = [random.randint(20, 24) for _ in range(5)]
    diffs = random.sample([3, 5, 6, 8, 10], 5)
    highs = [lows[i] + diffs[i] for i in range(5)]
    ans = max(diffs) - min(diffs)
    kq_str = str(ans)
    rows = '\\\\\n\\hline\n'.join('%s & $%d$ & $%d$' % (days[i], lows[i], highs[i]) for i in range(5))
    noidungcauhoi = (
        'Bảng dự báo nhiệt độ trong $5$ ngày tại một thành phố như sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|}\n'
        '\\hline\n'
        'Ngày & Nhiệt độ thấp nhất ($^\\circ\\text{C}$) & Nhiệt độ cao nhất ($^\\circ\\text{C}$) \\\\\n'
        '\\hline\n'
        '%s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Gọi biên độ nhiệt trong ngày là hiệu giữa nhiệt độ cao nhất và thấp nhất của ngày đó. Hỏi hiệu giữa biên độ nhiệt lớn nhất và biên độ nhiệt nhỏ nhất trong $5$ ngày bằng bao nhiêu $^\\circ\\text{C}$?'
    ) % rows
    diff_desc = '; '.join('%s: $%d - %d = %d^\\circ\\text{C}$' % (days[i], highs[i], lows[i], diffs[i]) for i in range(5))
    loigiai = ('Biên độ nhiệt từng ngày là: %s.\\\\\nBiên độ lớn nhất là $%d^\\circ\\text{C}$, nhỏ nhất là $%d^\\circ\\text{C}$.\\\\\nHiệu cần tìm là: $%d - %d = %d$ ($^\\circ\\text{C}$). Vậy đáp án là $%d$.' % (diff_desc, max(diffs), min(diffs), max(diffs), min(diffs), ans, ans))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
