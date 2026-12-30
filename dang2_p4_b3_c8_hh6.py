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
def bt_dang2_p4_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    ab_10 = random.choice([25, 32, 35, 42])
    bc_10 = random.choice([18, 25, 28, 34])
    ac_10 = ab_10 + bc_10
    bd_cm = random.choice([2, 3, 4])
    ab_dm = Decimal(str(ab_10)) / Decimal('100')
    ab_cm = Decimal(str(ab_10)) / Decimal('10')
    bc_cm = Decimal(str(bc_10)) / Decimal('10')
    ac_mm = ac_10 * 10
    ac_cm = Decimal(str(ac_10)) / Decimal('10')
    bd_d = Decimal(str(bd_cm))
    ad_d = ab_cm + bd_d
    cd_d = abs(bd_d - bc_cm)
    noidungcauhoi = (
        'Cho ba điểm $%s, %s, %s$ biết $%s%s = %s\\text{ dm}$, $%s%s = %s\\text{ cm}$ và $%s%s = %d\\text{ mm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh rằng trong ba điểm $%s, %s, %s$ có một điểm nằm giữa hai điểm còn lại và chỉ rõ điểm đó.\n'
        '\\item Lấy điểm $%s$ nằm trên tia đối của tia $%s%s$ sao cho $%s%s = %d\\text{ cm}$. Tính độ dài hai đoạn thẳng $%s%s$ và $%s%s$ (theo đơn vị $\\text{cm}$).\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pA, pB, _fmt_dec(ab_dm), pB, pC, _fmt_dec(bc_cm), pA, pC, ac_mm, pA, pB, pC, pD, pB, pA, pB, pD, bd_cm, pA, pD, pC, pD)
    if bd_d > bc_cm:
        cd_reason = 'Vì $%s$ và $%s$ cùng nằm trên tia $%s%s$ (tia đối của tia $%s%s$) với $%s%s < %s%s$ ($%s < %d$), nên $%s$ nằm giữa $%s$ và $%s$, suy ra $%s%s = %s%s - %s%s = %d - %s = %s\\text{ (cm)}$.' % (pC, pD, pB, pC, pB, pA, pB, pC, pB, pD, _fmt_dec(bc_cm), bd_cm, pC, pB, pD, pC, pD, pB, pD, pB, pC, bd_cm, _fmt_dec(bc_cm), _fmt_dec(cd_d))
    else:
        cd_reason = 'Vì $%s$ và $%s$ cùng nằm trên tia $%s%s$ (tia đối của tia $%s%s$) với $%s%s < %s%s$ ($%d < %s$), nên $%s$ nằm giữa $%s$ và $%s$, suy ra $%s%s = %s%s - %s%s = %s - %d = %s\\text{ (cm)}$.' % (pC, pD, pB, pC, pB, pA, pB, pD, pB, pC, bd_cm, _fmt_dec(bc_cm), pD, pB, pC, pC, pD, pB, pC, pB, pD, _fmt_dec(bc_cm), bd_cm, _fmt_dec(cd_d))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đổi các độ dài về cùng đơn vị $\\text{cm}$: $%s%s = %s\\text{ dm} = %s\\text{ cm}$; $%s%s = %d\\text{ mm} = %s\\text{ cm}$.\\\\\n'
        'Ta thấy: $%s%s + %s%s = %s + %s = %s = %s%s$.\\\\\n'
        'Vì tổng độ dài hai đoạn thẳng $%s%s$ và $%s%s$ bằng độ dài đoạn thẳng $%s%s$, nên điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.\n'
        '\\item Vì $%s$ nằm giữa $%s$ và $%s$ nên hai tia $%s%s$ và $%s%s$ là hai tia đối nhau; do đó tia đối của tia $%s%s$ chính là tia $%s%s$.\\\\\n'
        '- Vì $%s$ nằm trên tia đối của tia $%s%s$ ($%s \\ne %s$) nên điểm $%s$ nằm giữa hai điểm $%s$ và $%s$, suy ra: $%s%s = %s%s + %s%s = %s + %d = %s\\text{ (cm)}$.\\\\\n'
        '- %s\n'
        '\\end{enumEX}'
    ) % (pA, pB, _fmt_dec(ab_dm), _fmt_dec(ab_cm), pA, pC, ac_mm, _fmt_dec(ac_cm), pA, pB, pB, pC, _fmt_dec(ab_cm), _fmt_dec(bc_cm), _fmt_dec(ac_cm), pA, pC, pA, pB, pB, pC, pA, pC, pB, pA, pC, pB, pA, pC, pB, pA, pB, pC, pB, pA, pB, pC, pD, pB, pA, pD, pB, pB, pA, pD, pA, pD, pA, pB, pB, pD, _fmt_dec(ab_cm), bd_cm, _fmt_dec(ad_d), cd_reason)
    return _p4_wrap(noidungcauhoi, loigiai)
