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
def bt_dang20_p3_b6_c9_ds6(self):
    while True:
        n = random.choice([25, 40, 50, 80, 100])
        ke = random.randint(int(0.55 * n), n - 4)
        ko = n - ke
        diff_games = ke - ko
        diff_prob = Decimal(ke - ko) / Decimal(n)
        kq_str = _fmt_dec(diff_prob)
        sd = format(diff_prob.normalize(), 'f')
        if diff_games >= 4 and ('.' not in sd or len(sd.split('.')[1]) <= 2) and len(kq_str) <= 4:
            break
    pe_s = _fmt_dec(Decimal(ke) / Decimal(n))
    po_s = _fmt_dec(Decimal(ko) / Decimal(n))
    noidungcauhoi = (
        'Trong “Trò chơi xúc xắc” (tích hai số chấm chẵn thì $E$ được điểm, lẻ thì $O$ được điểm), tổng kết $%d$ ván chơi của cả lớp thấy không có ván hòa '
        'và số ván $E$ thắng nhiều hơn số ván $O$ thắng là $%d$ ván. '
        'Tính hiệu giữa xác suất thực nghiệm của sự kiện “$E$ thắng” và xác suất thực nghiệm của sự kiện “$O$ thắng” (viết dạng số thập phân dùng dấu phẩy).'
    ) % (n, diff_games)
    loigiai = (
        'Số ván $E$ thắng là: $(%d + %d) : 2 = %d$ (ván); số ván $O$ thắng là: $%d - %d = %d$ (ván).\\\\\n'
        'Xác suất thực nghiệm “$E$ thắng” là $\\dfrac{%d}{%d} = %s$; xác suất thực nghiệm “$O$ thắng” là $\\dfrac{%d}{%d} = %s$.\\\\\n'
        'Hiệu hai xác suất thực nghiệm là: $%s - %s = %s$.'
    ) % (n, diff_games, ke, n, ke, ko, ke, n, pe_s, ko, n, po_s, pe_s, po_s, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
