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


def bt_dang3_p3_b2_c9_ds6(self):
    sides = random.sample([3, 4, 5, 6, 8], 4)
    lens = [random.randint(3, 8) for _ in range(4)]
    perims = [s * l for s, l in zip(sides, lens)]
    while sum(perims) % 4 != 0:
        lens = [random.randint(3, 8) for _ in range(4)]
        perims = [s * l for s, l in zip(sides, lens)]
    avg = sum(perims) // 4
    ans = perims[2]
    kq_str = str(ans)
    noidungcauhoi = (
        'Bảng thống kê sau ghi thông tin về bốn đa giác đều $G_1, G_2, G_3, G_4$, trong đó có hai ô bị che khuất (biết trung bình cộng chu vi của cả bốn đa giác bằng $%d\\text{ cm}$):\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Đa giác đều & $G_1$ & $G_2$ & $G_3$ & $G_4$ \\\\\n'
        '\\hline\n'
        'Số cạnh & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Độ dài cạnh ($\\text{cm}$) & $%d$ & $%d$ & ? & $%d$ \\\\\n'
        '\\hline\n'
        'Chu vi ($\\text{cm}$) & $%d$ & $%d$ & ? & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Tính chu vi (đơn vị $\\text{cm}$) của đa giác $G_3$.'
    ) % (avg, sides[0], sides[1], sides[2], sides[3], lens[0], lens[1], lens[3], perims[0], perims[1], perims[3])
    loigiai = 'Tổng chu vi của cả bốn đa giác là: $4 \\cdot %d = %d\\text{ (cm)}$.\\\\\nChu vi của đa giác $G_3$ là: $%d - (%d + %d + %d) = %d\\text{ (cm)}$. Vậy đáp án là $%d$.' % (avg, sum(perims), sum(perims), perims[0], perims[1], perims[3], ans, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
