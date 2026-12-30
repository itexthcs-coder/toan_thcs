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
def bt_dang19_p4_b6_c9_ds6(self):
    while True:
        n1, n2 = random.choice([20, 25]), random.choice([20, 25])
        e1 = random.randint(int(0.65 * n1), n1 - 2)
        e2 = random.randint(int(0.65 * n2), n2 - 2)
        o1, o2 = n1 - e1, n2 - e2
        n_tot = n1 + n2
        e_tot, o_tot = e1 + e2, o1 + o2
        if n_tot in (40, 50):
            break
    fmt = lambda k, d: ('\\dfrac{%d}{%d}' % (Fraction(k, d).numerator, Fraction(k, d).denominator), _fmt_dec(Decimal(k * 100) / Decimal(d)))
    fe1, pe1 = fmt(e1, n1)
    fe2, pe2 = fmt(e2, n2)
    fet, pet = fmt(e_tot, n_tot)
    fot, pot = fmt(o_tot, n_tot)
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\nNhóm chơi & Tổng số cặp chơi & Số ván $E$ thắng & Số ván $O$ thắng \\\\\n\\hline\nNhóm $1$ & $%d$ & $%d$ & $%d$ \\\\\n\\hline\nNhóm $2$ & $%d$ & $%d$ & $%d$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (n1, e1, o1, n2, e2, o2)
    noidungcauhoi = (
        'Hai lớp thực hành “Trò chơi xúc xắc” với luật: ở mỗi lần gieo đồng thời hai con xúc xắc, nếu tích số chấm là số chẵn thì $E$ được $1$ điểm, '
        'nếu tích số chấm là số lẻ thì $O$ được $1$ điểm; ai đạt $20$ điểm trước thì thắng. Kết quả tổng hợp của hai nhóm cặp chơi như sau:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính xác suất thực nghiệm của sự kiện “$E$ thắng” ở Nhóm $1$, ở Nhóm $2$ và trên toàn bộ $%d$ cặp chơi.\n'
        '\\item Tính xác suất thực nghiệm chung của sự kiện “$O$ thắng” và giải thích dựa vào tính chất chẵn lẻ vì sao trong mỗi lượt gieo, khả năng $E$ được điểm cao hơn $O$.\n'
        '\\end{enumEX}'
    ) % (tbl, n_tot)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xác suất thực nghiệm của sự kiện “$E$ thắng”:\\\\\n'
        '- Nhóm $1$: $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Nhóm $2$: $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Toàn bộ $%d$ cặp: $\\dfrac{%d + %d}{%d} = \\dfrac{%d}{%d} = %s = %s\\%%$.\n'
        '\\item Xác suất thực nghiệm chung của sự kiện “$O$ thắng” là $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        'Trong $36$ cặp số chấm $(a; b)$ khi gieo hai con xúc xắc, tích $a \\cdot b$ là số lẻ chỉ xảy ra khi cả $a$ và $b$ đều lẻ (chỉ có $3 \\cdot 3 = 9$ cặp), '
        'trong khi có tới $36 - 9 = 27$ cặp cho tích chẵn. Do đó khả năng ghi điểm ở mỗi lượt của $E$ cao hơn hẳn $O$, dẫn tới tỉ lệ $E$ thắng cao hơn.\n'
        '\\end{enumEX}'
    ) % (
        e1, n1, fe1, pe1,
        e2, n2, fe2, pe2,
        n_tot, e1, e2, n_tot, e_tot, n_tot, fet, pet,
        o_tot, n_tot, fot, pot
    )
    return _p4_wrap(noidungcauhoi, loigiai)
