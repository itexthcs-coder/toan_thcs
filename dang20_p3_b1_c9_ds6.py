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


def bt_dang20_p3_b1_c9_ds6(self):
    # Chon so ban chon Pho va Bun bo sao cho Pho / Bun = decimal dep trong [1.5..4.5]
    p_cnt, b_cnt, ratio_str = random.choice([
        (18, 8, '2,25'),
        (15, 6, '2,5'),
        (14, 4, '3,5'),
        (15, 4, '3,75'),
        (18, 12, '1,5'),
        (14, 8, '1,75'),
    ])
    c_cnt = random.randint(5, 9)
    d_cnt = random.randint(5, 9)
    noidungcauhoi = (
        'Khảo sát món ăn sáng yêu thích của các học sinh trong một lớp thu được kết quả ở bảng sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Món ăn & Phở bò & Bún cá & Bánh mì & Xôi \\\\\n'
        '\\hline\n'
        'Số học sinh & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Số học sinh chọn Phở bò gấp bao nhiêu lần số học sinh chọn Bún cá? (Viết kết quả dưới dạng số thập phân dùng dấu phẩy).'
    ) % (p_cnt, b_cnt, c_cnt, d_cnt)
    kq_str = ratio_str
    loigiai = ('Số học sinh chọn Phở bò là $%d$, số học sinh chọn Bún cá là $%d$.\\\\\nVậy số học sinh chọn Phở bò gấp: $%d : %d = %s$ (lần). Đáp án: $%s$.' % (p_cnt, b_cnt, p_cnt, b_cnt, ratio_str, ratio_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
