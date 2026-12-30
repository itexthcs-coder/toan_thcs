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


def bt_dang16_p4_b1_c9_ds6(self):
    days = ['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu', 'Thứ Bảy']
    weathers = ['Nắng ráo', 'Nhiều mây, không mưa', 'Có mây, mưa rào', 'Nắng ráo', 'Nhiều mây, mưa dông', 'Có mây, không mưa']
    lows = [random.randint(21, 24) for _ in range(6)]
    diffs = [random.randint(4, 9) for _ in range(6)]
    while len(set(diffs)) < 4:
        diffs = [random.randint(4, 9) for _ in range(6)]
    highs = [lows[i] + diffs[i] for i in range(6)]
    mx_diff = max(diffs)
    mx_days = [days[i] for i in range(6) if diffs[i] == mx_diff]
    rows = '\\\\\n\\hline\n'.join('%s & %s & $%d$ & $%d$' % (days[i], weathers[i], lows[i], highs[i]) for i in range(6))
    noidungcauhoi = (
        'Bảng dưới đây trích từ bản tin dự báo thời tiết $6$ ngày tới của một địa phương:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|l|c|c|}\n'
        '\\hline\n'
        'Ngày & Thời tiết & Thấp nhất ($^\\circ\\text{C}$) & Cao nhất ($^\\circ\\text{C}$) \\\\\n'
        '\\hline\n'
        '%s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê các ngày được dự báo không mưa và cho biết thông tin nào trong bảng là số liệu, thông tin nào không phải là số liệu.\n'
        '\\item Tính nhiệt độ thấp nhất, nhiệt độ cao nhất trong $6$ ngày và tìm ngày có sự chênh lệch nhiệt độ trong ngày lớn nhất.\n'
        '\\end{enumEX}'
    ) % rows
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Các ngày được dự báo không mưa gồm $4$ ngày: Thứ Hai, Thứ Ba, Thứ Năm và Thứ Bảy.\\\\\n'
        '- Dữ liệu là số liệu: cột nhiệt độ thấp nhất và cột nhiệt độ cao nhất.\\\\\n'
        '- Dữ liệu không phải là số liệu: cột Ngày và cột Thời tiết.\n'
        '\\item Trong $6$ ngày: nhiệt độ thấp nhất đạt $%d^\\circ\\text{C}$, nhiệt độ cao nhất đạt $%d^\\circ\\text{C}$.\\\\\n'
        'Chênh lệch nhiệt độ từng ngày lần lượt là: %s.\\\\\n'
        'Ngày có sự chênh lệch nhiệt độ lớn nhất là %s (với mức chênh lệch $%d^\\circ\\text{C}$).\n'
        '\\end{enumEX}'
    ) % (min(lows), max(highs), '; '.join('%s: $%d^\\circ\\text{C}$' % (days[i], diffs[i]) for i in range(6)), ', '.join(mx_days), mx_diff)
    return _p4_wrap(noidungcauhoi, loigiai)
