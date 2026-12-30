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
def bt_dang12_p3_b6_c9_ds6(self):
    outcomes = ['SS', 'SN', 'NS', 'NN']
    while True:
        seq = [random.choice(outcomes) for _ in range(20)]
        mode = random.choice([1, 2])
        if mode == 1:
            cond_txt = 'Đồng xu thứ nhất ra mặt Sấp hoặc cả hai đồng xu cùng ra mặt Ngửa'
            k = sum(1 for o in seq if o[0] == 'S' or o == 'NN')
        else:
            cond_txt = 'Hai đồng xu ra hai mặt khác nhau'
            k = sum(1 for o in seq if o in ('SN', 'NS'))
        dec = Decimal(k) / Decimal(20)
        kq_str = _fmt_dec(dec)
        if 4 <= k <= 17 and len(kq_str) <= 4:
            break
    seq_s = '; '.join('$(%s;%s)$' % (o[0], o[1]) for o in seq)
    noidungcauhoi = (
        'Tung đồng thời hai đồng xu cân đối phân biệt (thứ nhất và thứ hai) liên tiếp $20$ lần và ghi lại dãy kết quả ($S$: sấp, $N$: ngửa):\\\\\n'
        '%s.\\\\\n'
        'Tính xác suất thực nghiệm (viết dạng số thập phân) của sự kiện “%s”.'
    ) % (seq_s, cond_txt)
    loigiai = (
        'Đếm trực tiếp trong $20$ lần tung thấy có $%d$ lần thỏa mãn sự kiện “%s”.\\\\\n'
        'Xác suất thực nghiệm cần tìm là: $\\dfrac{%d}{20} = %s$.'
    ) % (k, cond_txt, k, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
