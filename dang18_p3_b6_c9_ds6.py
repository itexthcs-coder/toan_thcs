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
def bt_dang18_p3_b6_c9_ds6(self):
    while True:
        n1 = random.choice([20, 25, 30, 40])
        miss1 = random.randint(3, n1 // 2)
        hit1 = n1 - miss1
        n2 = random.choice([20, 25, 40, 50])
        p2 = random.choice([40, 50, 60, 70, 75, 80, 85, 90])
        if (n2 * p2) % 100 != 0:
            continue
        hit2 = (n2 * p2) // 100
        n_tot = n1 + n2
        hit_tot = hit1 + hit2
        if n_tot in (40, 50, 80, 100):
            dec = Decimal(hit_tot) / Decimal(n_tot)
            kq_str = _fmt_dec(dec)
            sd = format(dec.normalize(), 'f')
            if ('.' not in sd or len(sd.split('.')[1]) <= 2) and len(kq_str) <= 4:
                break
    noidungcauhoi = (
        'Trong buổi tập bóng rổ của bạn Hùng:\\\\\n'
        '- Hiệp $1$: Hùng ném $%d$ quả thì có $%d$ quả ném trượt.\\\\\n'
        '- Hiệp $2$: Hùng ném thêm $%d$ quả với xác suất thực nghiệm ném trúng của riêng hiệp $2$ là $%d\\%%$.\\\\\n'
        'Tính xác suất thực nghiệm ném trúng chung của Hùng trong cả hai hiệp (viết dạng số thập phân dùng dấu phẩy).'
    ) % (n1, miss1, n2, p2)
    loigiai = (
        '- Hiệp $1$, số quả ném trúng là: $%d - %d = %d$ (quả).\\\\\n'
        '- Hiệp $2$, số quả ném trúng là: $%d \\cdot %d\\%% = %d$ (quả).\\\\\n'
        'Tổng số quả ném trúng là $%d + %d = %d$ trên tổng số $%d + %d = %d$ quả.\\\\\n'
        'Xác suất thực nghiệm cần tìm là: $\\dfrac{%d}{%d} = %s$.'
    ) % (n1, miss1, hit1, n2, p2, hit2, hit1, hit2, hit_tot, n1, n2, n_tot, hit_tot, n_tot, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
