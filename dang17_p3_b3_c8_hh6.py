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
def bt_dang17_p3_b3_c8_hh6(self):
    g_cm = random.choice([16, 18, 20])
    k = random.choice([5, 6, 7])
    rem_cm = random.choice([10, 12, 14, 16, 18, 20])
    tot_cm = k * g_cm + rem_cm
    tot_m = Decimal(str(tot_cm)) / Decimal('100')
    kq_str = _fmt_dec(tot_m)
    noidungcauhoi = (
        'Bạn Minh đo chiều dài mặt bàn học hình chữ nhật từ mép trái $A$ đến mép phải $B$ bằng gang tay: đặt liên tiếp $%d$ gang tay thẳng hàng từ $A$ đến điểm $M$ nằm giữa $A$ và $B$. '
        'Phần còn lại $MB$ đo bằng thước thẳng được $%d\\text{ cm}$. Biết mỗi gang tay của Minh dài $%d\\text{ cm}$. '
        'Tính chiều dài mặt bàn học đó theo đơn vị mét.'
    ) % (k, rem_cm, g_cm)
    loigiai = (
        'Độ dài đoạn $AM$ là: $%d \\cdot %d = %d\\text{ (cm)}$.\\\\\n'
        'Vì điểm $M$ nằm giữa hai đầu mút $A$ và $B$ nên chiều dài mặt bàn là: $AB = AM + MB = %d + %d = %d\\text{ (cm)}$.\\\\\n'
        'Đổi sang đơn vị mét: $%d\\text{ cm} = %s\\text{ m}$.'
    ) % (k, g_cm, k * g_cm, k * g_cm, rem_cm, tot_cm, tot_cm, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
