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
def bt_dang19_p3_b5_c9_ds6(self):
    mains_pool = ['Cơm gà', 'Phở bò', 'Bún chả', 'Mì Ý', 'Bánh mì chảo']
    drinks_pool = ['Trà đào', 'Nước cam', 'Sữa đậu', 'Trà sữa', 'Cà phê']
    while True:
        mains = random.sample(mains_pool, 4)
        drinks = random.sample(drinks_pool, 4)
        pm = sorted(random.sample([30, 35, 40, 45, 50, 55, 60], 4))
        pd_list = sorted(random.sample([15, 20, 25, 30, 35, 40], 4))
        M = random.choice([65, 70, 75, 80, 85])
        div_k = random.choice([10, 15])
        fav = [
            (mains[i], drinks[j], pm[i] + pd_list[j])
            for i in range(4) for j in range(4)
            if (pm[i] + pd_list[j]) <= M and (pm[i] + pd_list[j]) % div_k == 0
        ]
        ans = len(fav)
        if 2 <= ans <= 10:
            break
    m_desc = ', '.join('%s ($%d$ nghìn)' % (mains[i], pm[i]) for i in range(4))
    d_desc = ', '.join('%s ($%d$ nghìn)' % (drinks[j], pd_list[j]) for j in range(4))
    fav_s = '; '.join('(%s; %s: $%d$)' % (u, v, s) for u, v, s in fav)
    noidungcauhoi = (
        'Một quán ăn cho khách hàng chọn ngẫu nhiên $1$ món chính trong $4$ món gồm %s và $1$ đồ uống trong $4$ loại gồm %s để tạo thành một phần ăn. '
        'Có bao nhiêu kết quả có thể (món chính; đồ uống) thuận lợi cho sự kiện: “Tổng giá tiền của phần ăn không vượt quá $%d$ nghìn đồng và là bội của $%d$ nghìn đồng”?'
    ) % (m_desc, d_desc, M, div_k)
    loigiai = (
        'Có tất cả $4 \\cdot 4 = 16$ phần ăn có thể chọn.\\\\\n'
        'Các phần ăn có tổng giá tiền không vượt quá $%d$ và chia hết cho $%d$ (đơn vị: nghìn đồng) gồm:\\\\\n%s.\\\\\n'
        'Vậy có $%d$ kết quả thuận lợi.'
    ) % (M, div_k, fav_s, ans)
    return _p3_wrap(noidungcauhoi, str(ans), loigiai)
