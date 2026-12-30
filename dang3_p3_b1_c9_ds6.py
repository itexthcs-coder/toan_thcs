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


def bt_dang3_p3_b1_c9_ds6(self):
    c1 = random.randint(2, 6)
    c2 = random.randint(3, 7)
    c3 = random.randint(2, 6)
    w1, w2, w3 = random.choice([(10, 8, 5), (5, 3, 1), (10, 5, 2)])
    tot_pts = w1 * c1 + w2 * c2 + w3 * c3
    noidungcauhoi = (
        'Bảng sau ghi lại số lần đạt các mức điểm $%d, %d, %d$ trong một đợt thực nghiệm bằng vạch kiểm đếm (mỗi gạch $/$ ứng với $1$ lần):\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|}\n'
        '\\hline\n'
        'Mức $%d$ điểm & %s \\\\\n'
        '\\hline\n'
        'Mức $%d$ điểm & %s \\\\\n'
        '\\hline\n'
        'Mức $%d$ điểm & %s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Tính tổng số điểm thu được từ toàn bộ các lần trong bảng trên.'
    ) % (w1, w2, w3, w1, '/' * c1, w2, '/' * c2, w3, '/' * c3)
    kq_str = str(tot_pts)
    loigiai = ('Đếm số vạch ở mỗi dòng: mức $%d$ điểm có $%d$ lần; mức $%d$ điểm có $%d$ lần; mức $%d$ điểm có $%d$ lần.\\\\\nTổng số điểm là: $%d \\cdot %d + %d \\cdot %d + %d \\cdot %d = %d + %d + %d = %d$.\\\\\nVậy đáp án là $%d$.' % (w1, c1, w2, c2, w3, c3, w1, c1, w2, c2, w3, c3, w1 * c1, w2 * c2, w3 * c3, tot_pts, tot_pts))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
