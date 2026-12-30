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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')


def bt_dang20_p2_b1_c9_ds6(self):
    bad_food = random.choice(['nước ngọt có ga', 'rượu vang', 'trà sữa'])
    bad_cap = random.choice(['Đà Nẵng', 'Hải Phòng', 'Thành phố Hồ Chí Minh'])
    bad_plant = random.choice(['vi khuẩn', 'nấm men'])
    noidungcauhoi = 'Xét tính hợp lí và phân loại dữ liệu trong bốn tình huống thu thập dữ liệu thực tế sau:'
    p1 = (
        ('\\True Trong dãy tên các món ăn yêu thích "Bánh chưng, phở bò, canh cua, %s", dữ liệu không hợp lí là "%s"' % (bad_food, bad_food),
         'Đúng. "%s" là đồ uống, không phải món ăn.' % bad_food),
        ('Dãy tên các món ăn yêu thích "Bánh chưng, phở bò, canh cua, %s" là dãy số liệu' % bad_food,
         'Sai. Tên các món ăn không phải là số nên không phải số liệu.'),
    )
    p2 = (
        ('\\True Trong dãy thủ đô một số quốc gia châu Á "Hà Nội, Bắc Kinh, Tokyo, Paris, %s", có đúng $2$ dữ liệu không hợp lí' % bad_cap,
         'Đúng. Paris là thủ đô ở châu Âu (Pháp), còn %s là thành phố của Việt Nam chứ không phải thủ đô.' % bad_cap),
        ('Trong dãy "Hà Nội, Bắc Kinh, Tokyo, Paris, %s" về thủ đô châu Á, chỉ có $1$ dữ liệu không hợp lí' % bad_cap,
         'Sai. Cả Paris (châu Âu) và %s (không phải thủ đô) đều không hợp lí, tức có $2$ dữ liệu.' % bad_cap),
    )
    p3 = (
        ('\\True Dãy tên các loài thực vật "Dương xỉ, thông, dừa, rêu, %s" có dữ liệu không hợp lí là "%s"' % (bad_plant, bad_plant),
         'Đúng. "%s" không thuộc giới thực vật.' % bad_plant),
        ('Để khảo sát phương tiện đi lại đến trường của các thầy cô giáo trong trường, phương pháp tốt nhất là đo bằng thước',
         'Sai. Phương pháp phù hợp nhất là lập phiếu hỏi.'),
    )
    p4 = (
        ('\\True Để điền các thông tin về "Môi trường sống, dạng thân, kiểu lá" của cây đậu và bèo tây, cách phù hợp là quan sát thực tế (hoặc tìm nguồn sách báo)',
         'Đúng. Ta có thể quan sát trực tiếp hai loài cây này hoặc tra cứu tài liệu sinh học có sẵn.'),
        ('Các thông tin "cây thân leo, sống dưới nước, lá kép" đều là các số liệu thống kê',
         'Sai. Đây là các mô tả bằng chữ nên là dữ liệu không phải là số.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
