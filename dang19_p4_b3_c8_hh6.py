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
def bt_dang19_p4_b3_c8_hh6(self):
    step_cm = random.choice([50, 60])
    step_d = Decimal(str(step_cm)) / Decimal('100')
    n1 = random.choice([10, 12, 14])
    n2 = random.choice([8, 10, 12])
    n3 = random.choice([6, 8, 10])
    am_d = Decimal(str(n1)) * step_d
    mn_d = Decimal(str(n2)) * step_d
    nb_d = Decimal(str(n3)) * step_d
    ab_d = am_d + mn_d + nb_d
    ret_steps = n3 + n2
    ret_d = mn_d + nb_d
    tot_steps = n1 + n2 + n3 + ret_steps
    tot_d = ab_d + ret_d
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.4,0);\n'
        '\\coordinate (M) at (2.2,0);\n'
        '\\coordinate (N) at (4.0,0);\n'
        '\\coordinate (B) at (5.8,0);\n'
        '\\draw[line width=1.2pt] (A)--(B);\n'
        '\\fill (A) circle (1.2pt) node[below] {$A$ (Cổng)};\n'
        '\\fill (M) circle (1.2pt) node[above] {$M$ (Bồn hoa)};\n'
        '\\fill (N) circle (1.2pt) node[below] {$N$ (Đài phun)};\n'
        '\\fill (B) circle (1.2pt) node[above] {$B$ (Cổng sau)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Một lối đi thẳng trong công viên đi qua bốn vị trí $A, M, N, B$ theo thứ tự như hình vẽ. Bạn Lan đo chiều dài lối đi bằng bước chân (trung bình mỗi bước dài $%s\\text{ m}$): từ $A$ đến $M$ hết $%d$ bước, từ $M$ đến $N$ hết $%d$ bước và từ $N$ đến $B$ hết $%d$ bước.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài các đoạn $AM, MN, NB$ và tổng chiều dài lối đi $AB$ (đơn vị: mét).\n'
        '\\item Nếu bạn Lan đi bộ thẳng từ cổng $A$ đến cổng sau $B$ rồi quay trở lại dừng tại bồn hoa $M$, hỏi tổng quãng đường bạn Lan đã đi dài khoảng bao nhiêu mét (tương ứng bao nhiêu bước chân)?\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(step_d), n1, n2, n3, tikz)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Độ dài ước lượng của từng chặng là:\\\\\n'
        '- $AM \\approx %d \\cdot %s = %s\\text{ (m)}$.\\\\\n'
        '- $MN \\approx %d \\cdot %s = %s\\text{ (m)}$.\\\\\n'
        '- $NB \\approx %d \\cdot %s = %s\\text{ (m)}$.\\\\\n'
        'Tổng chiều dài lối đi $AB$ là: $AB = AM + MN + NB \\approx %s + %s + %s = %s\\text{ (m)}$.\n'
        '\\item Từ $B$ quay lại dừng ở $M$ (do $N$ nằm giữa $M$ và $B$), quãng đường $BM$ dài: $BM = BN + NM \\approx %s + %s = %s\\text{ (m)}$ (gồm $%d + %d = %d$ bước chân).\\\\\n'
        'Vậy tổng quãng đường Lan đã đi dài khoảng: $AB + BM \\approx %s + %s = %s\\text{ (m)}$, tương ứng $%d + %d = %d$ bước chân.\n'
        '\\end{enumEX}'
    ) % (n1, _fmt_dec(step_d), _fmt_dec(am_d), n2, _fmt_dec(step_d), _fmt_dec(mn_d), n3, _fmt_dec(step_d), _fmt_dec(nb_d), _fmt_dec(am_d), _fmt_dec(mn_d), _fmt_dec(nb_d), _fmt_dec(ab_d), _fmt_dec(nb_d), _fmt_dec(mn_d), _fmt_dec(ret_d), n3, n2, ret_steps, _fmt_dec(ab_d), _fmt_dec(ret_d), _fmt_dec(tot_d), n1 + n2 + n3, ret_steps, tot_steps)
    return _p4_wrap(noidungcauhoi, loigiai)
