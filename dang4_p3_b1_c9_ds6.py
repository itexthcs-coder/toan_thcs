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


def bt_dang4_p3_b1_c9_ds6(self):
    g = [[random.randint(1, 4) for _ in range(3)] for _ in range(3)]
    pts_a = 8 * g[0][0] + 9 * g[0][1] + 10 * g[0][2]
    pts_b = 8 * g[1][0] + 9 * g[1][1] + 10 * g[1][2]
    pts_c = 8 * g[2][0] + 9 * g[2][1] + 10 * g[2][2]
    while len({pts_a, pts_b, pts_c}) < 3:
        g = [[random.randint(1, 4) for _ in range(3)] for _ in range(3)]
        pts_a = 8 * g[0][0] + 9 * g[0][1] + 10 * g[0][2]
        pts_b = 8 * g[1][0] + 9 * g[1][1] + 10 * g[1][2]
        pts_c = 8 * g[2][0] + 9 * g[2][1] + 10 * g[2][2]
    marks = [['\\checkmark ' * g[r][c] for c in range(3)] for r in range(3)]
    ans = max(pts_a, pts_b, pts_c) - min(pts_a, pts_b, pts_c)
    kq_str = str(ans)
    noidungcauhoi = (
        'Bảng thống kê số lần đạt điểm $8, 9, 10$ của ba bạn $A, B, C$ (mỗi dấu $\\checkmark$ ứng với $1$ lần đạt mức điểm đó) như sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|}\n'
        '\\hline\n'
        'Bạn & Điểm $8$ & Điểm $9$ & Điểm $10$ \\\\\n'
        '\\hline\n'
        '$A$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '$B$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '$C$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Hỏi tổng số điểm của bạn cao điểm nhất hơn tổng số điểm của bạn thấp điểm nhất bao nhiêu điểm?'
    ) % (marks[0][0], marks[0][1], marks[0][2], marks[1][0], marks[1][1], marks[1][2], marks[2][0], marks[2][1], marks[2][2])
    loigiai = ('Tổng số điểm của từng bạn:\\\\\n- Bạn $A$: $8 \\cdot %d + 9 \\cdot %d + 10 \\cdot %d = %d$ (điểm);\\\\\n- Bạn $B$: $8 \\cdot %d + 9 \\cdot %d + 10 \\cdot %d = %d$ (điểm);\\\\\n- Bạn $C$: $8 \\cdot %d + 9 \\cdot %d + 10 \\cdot %d = %d$ (điểm).\\\\\nChênh lệch giữa bạn cao nhất và thấp nhất là: $%d - %d = %d$ (điểm). Vậy đáp án là $%d$.' % (g[0][0], g[0][1], g[0][2], pts_a, g[1][0], g[1][1], g[1][2], pts_b, g[2][0], g[2][1], g[2][2], pts_c, max(pts_a, pts_b, pts_c), min(pts_a, pts_b, pts_c), ans, ans))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
