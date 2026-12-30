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
def bt_dang16_p3_b6_c9_ds6(self):
    while True:
        n1 = random.choice([80, 100, 120, 150, 200])
        p1 = random.choice([5, 10, 15, 20, 25])
        if (n1 * p1) % 100 != 0:
            continue
        def1 = (n1 * p1) // 100
        n2 = random.choice([80, 100, 120, 150])
        ok2 = random.randint(int(0.75 * n2), n2 - 4)
        def2 = n2 - ok2
        ans = def1 + def2
        if 10 <= ans <= 999:
            break
    noidungcauhoi = (
        'Bộ phận kiểm tra chất lượng của một xưởng sản xuất kiểm tra hai lô hàng:\\\\\n'
        '- Lô $1$: kiểm tra $%d$ sản phẩm thì thấy xác suất thực nghiệm của sự kiện “Sản phẩm bị lỗi” là $%d\\%%$.\\\\\n'
        '- Lô $2$: kiểm tra $%d$ sản phẩm thì thấy có $%d$ sản phẩm đạt chuẩn.\\\\\n'
        'Hỏi cả hai lô hàng có tổng cộng bao nhiêu sản phẩm bị lỗi?'
    ) % (n1, p1, n2, ok2)
    loigiai = (
        '- Số sản phẩm bị lỗi ở Lô $1$ là: $%d \\cdot %d\\%% = %d$ (sản phẩm).\\\\\n'
        '- Số sản phẩm bị lỗi ở Lô $2$ là: $%d - %d = %d$ (sản phẩm).\\\\\n'
        'Tổng số sản phẩm bị lỗi ở cả hai lô là: $%d + %d = %d$ (sản phẩm).'
    ) % (n1, p1, def1, n2, ok2, def2, def1, def2, ans)
    return _p3_wrap(noidungcauhoi, str(ans), loigiai)
