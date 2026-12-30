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


def bt_dang5_p4_b1_c9_ds6(self):
    g = [[random.randint(1, 4) for _ in range(3)] for _ in range(3)]
    marks = [['\\checkmark ' * g[r][c] for c in range(3)] for r in range(3)]
    r_sums = [sum(g[r]) for r in range(3)]
    c_sums = [sum(g[r][c] for r in range(3)) for c in range(3)]
    col_pick = random.choice([0, 1, 2])
    d_val = [8, 9, 10][col_pick]
    noidungcauhoi = (
        'Bảng thống kê số lần đạt điểm tốt trong tháng của ba thành viên nhóm I (mỗi dấu $\\checkmark$ ứng với $1$ lần) được cho như sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|}\n'
        '\\hline\n'
        'Thành viên & Điểm $8$ & Điểm $9$ & Điểm $10$ \\\\\n'
        '\\hline\n'
        'Bạn $X$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        'Bạn $Y$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        'Bạn $Z$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Dựa vào bảng trên, hãy lập bảng thống kê số lần đạt Điểm $%d$ của từng thành viên trong nhóm I.\n'
        '\\item Ngoài thông tin ở câu a), em hãy nêu thêm hai thông tin toán học rút ra được từ bảng thống kê ban đầu (kèm số liệu cụ thể).\n'
        '\\end{enumEX}'
    ) % (marks[0][0], marks[0][1], marks[0][2], marks[1][0], marks[1][1], marks[1][2], marks[2][0], marks[2][1], marks[2][2], d_val)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bảng số lần đạt Điểm $%d$ của các thành viên trong nhóm I:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|}\n'
        '\\hline\n'
        'Thành viên & Số điểm $%d$ \\\\\n'
        '\\hline\n'
        'Bạn $X$ & $%d$ \\\\\n'
        '\\hline\n'
        'Bạn $Y$ & $%d$ \\\\\n'
        '\\hline\n'
        'Bạn $Z$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Hai thông tin khác rút ra từ bảng ban đầu:\\\\\n'
        '- Tổng số điểm tốt ($8, 9, 10$) của từng bạn lần lượt là: Bạn $X$ có $%d$ lần, Bạn $Y$ có $%d$ lần, Bạn $Z$ có $%d$ lần.\\\\\n'
        '- Tổng số điểm $8, 9, 10$ của cả nhóm lần lượt là: $%d$ điểm $8$, $%d$ điểm $9$ và $%d$ điểm $10$ (tổng cộng $%d$ điểm tốt).\n'
        '\\end{enumEX}'
    ) % (d_val, d_val, g[0][col_pick], g[1][col_pick], g[2][col_pick], r_sums[0], r_sums[1], r_sums[2], c_sums[0], c_sums[1], c_sums[2], sum(r_sums))
    return _p4_wrap(noidungcauhoi, loigiai)
