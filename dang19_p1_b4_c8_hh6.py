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


def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang19_p1_b4_c8_hh6(self):
    ab_dm_10 = random.choice([12, 14, 16, 18])
    ab_dm = Decimal(str(ab_dm_10)) / Decimal('10')
    ab_cm = ab_dm_10
    am_cm = Decimal(str(ab_cm)) / Decimal('2')
    cd_cm = random.choice([10, 14, 16, 20])
    while cd_cm == ab_cm:
        cd_cm += 2
    cn_cm = Decimal(str(cd_cm)) / Decimal('2')
    noidungcauhoi = ('Cho $M$ là trung điểm của đoạn thẳng $AB = %s\\text{ dm}$ và $N$ là trung điểm của đoạn thẳng $CD = %d\\text{ cm}$. Khẳng định nào sau đây đúng?' % (_fmt_dec(ab_dm), cd_cm))
    if am_cm > cn_cm:
        da = '$AM > CN$'
        ds = ['$AM < CN$', '$AM = CN$', '$AB < CD$']
        rel_str = '$%s\\text{ cm} > %s\\text{ cm}$ nên $AM > CN$' % (_fmt_dec(am_cm), _fmt_dec(cn_cm))
    else:
        da = '$AM < CN$'
        ds = ['$AM > CN$', '$AM = CN$', '$AB > CD$']
        rel_str = '$%s\\text{ cm} < %s\\text{ cm}$ nên $AM < CN$' % (_fmt_dec(am_cm), _fmt_dec(cn_cm))
    loigiai = ('Đổi $AB = %s\\text{ dm} = %d\\text{ cm}$.\\\\\nTa có $AM = \\dfrac{AB}{2} = \\dfrac{%d}{2} = %s\\text{ cm}$ và $CN = \\dfrac{CD}{2} = \\dfrac{%d}{2} = %s\\text{ cm}$.\\\\\nVì %s.' % (_fmt_dec(ab_dm), ab_cm, ab_cm, _fmt_dec(am_cm), cd_cm, _fmt_dec(cn_cm), rel_str))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
