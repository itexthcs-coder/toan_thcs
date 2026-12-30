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
def bt_dang3_p4_b6_c9_ds6(self):
    while True:
        n = random.choice([80, 100])
        base = [random.randint(8, n // 4) for _ in range(5)]
        c6 = n - sum(base)
        cnts = base + [c6]
        if c6 >= 8:
            break
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|c|}\n'
        '\\hline\nSố chấm xuất hiện & $1$ & $2$ & $3$ & $4$ & $5$ & $6$ \\\\\n\\hline\nSố lần & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % tuple(cnts)
    k_ev = cnts[1] + cnts[3] + cnts[5]
    k_gt2 = sum(cnts[2:])
    k_d6 = cnts[0] + cnts[1] + cnts[2] + cnts[5]
    def fmt(k):
        fr = Fraction(k, n)
        return '\\dfrac{%d}{%d}' % (fr.numerator, fr.denominator), _fmt_dec(Decimal(k * 100) / Decimal(n))
    f_ev, p_ev = fmt(k_ev)
    f_gt2, p_gt2 = fmt(k_gt2)
    f_d6, p_d6 = fmt(k_d6)
    noidungcauhoi = (
        'Gieo một con xúc xắc cân đối $%d$ lần và ghi lại số chấm xuất hiện ở mỗi lần gieo như bảng sau:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính xác suất thực nghiệm (dạng phân số tối giản và phần trăm) của hai sự kiện: “Số chấm xuất hiện là số chẵn” và “Số chấm xuất hiện lớn hơn $2$”.\n'
        '\\item Tính xác suất thực nghiệm của sự kiện “Số chấm xuất hiện là ước của $6$”. Có thể có sự kiện nào có xác suất thực nghiệm lớn hơn $1$ không? Vì sao?\n'
        '\\end{enumEX}'
    ) % (n, tbl)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item - Số lần xuất hiện số chấm chẵn ($2; 4; 6$) là $%d + %d + %d = %d$ (lần).\\\\\n'
        'Xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Số lần xuất hiện số chấm lớn hơn $2$ ($3; 4; 5; 6$) là $%d + %d + %d + %d = %d$ (lần).\\\\\n'
        'Xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s = %s\\%%$.\n'
        '\\item Các ước của $6$ trên con xúc xắc gồm $1; 2; 3; 6$, xuất hiện $%d + %d + %d + %d = %d$ lần.\\\\\n'
        'Xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        'Không thể có sự kiện nào có xác suất thực nghiệm lớn hơn $1$ vì số lần sự kiện xảy ra $k$ không bao giờ vượt quá tổng số lần gieo $n$ ($k \\le n \\Rightarrow \\dfrac{k}{n} \\le 1$).\n'
        '\\end{enumEX}'
    ) % (
        cnts[1], cnts[3], cnts[5], k_ev, k_ev, n, f_ev, p_ev,
        cnts[2], cnts[3], cnts[4], cnts[5], k_gt2, k_gt2, n, f_gt2, p_gt2,
        cnts[0], cnts[1], cnts[2], cnts[5], k_d6, k_d6, n, f_d6, p_d6
    )
    return _p4_wrap(noidungcauhoi, loigiai)
