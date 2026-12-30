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


def bt_dang14_p3_b3_c9_ds6(self):
    g = random.choice([4, 5, 6, 8, 9, 12])
    mults = random.choice([(2, 3, 5, 7), (1, 4, 5, 6), (2, 5, 7, 9), (3, 4, 6, 7)])
    vals = [g * m for m in mults]
    ans = sum(mults)
    kq_str = str(ans)
    noidungcauhoi = (
        'Cho bảng thống kê số liệu của bốn nhóm $A, B, C, D$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số liệu & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Để biểu diễn bảng trên bằng biểu đồ cột sao cho đỉnh mỗi cột trùng đúng một vạch chia trên trục đứng với bước chia $d$ lớn nhất có thể ($d = \\text{ƯCLN}(%d, %d, %d, %d)$), tổng số khoảng chia ứng với chiều cao của cả bốn cột cộng lại bằng bao nhiêu?'
    ) % (vals[0], vals[1], vals[2], vals[3], vals[0], vals[1], vals[2], vals[3])
    loigiai = 'Ta có $d = \\text{ƯCLN}(%d, %d, %d, %d) = %d$.\\\\\nSố khoảng chia tương ứng với chiều cao từng cột là: $%d, %d, %d, %d$.\\\\\nTổng số khoảng chia cần tìm là: $%d + %d + %d + %d = %d$. Vậy đáp án là $%d$.' % (vals[0], vals[1], vals[2], vals[3], g, mults[0], mults[1], mults[2], mults[3], mults[0], mults[1], mults[2], mults[3], ans, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
