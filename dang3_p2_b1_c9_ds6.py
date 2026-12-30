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


def bt_dang3_p2_b1_c9_ds6(self):
    n_toss = random.choice([20, 30, 50])
    noidungcauhoi = 'Xét các cách thức thu thập dữ liệu được đề xuất trong những tình huống dưới đây:'
    p1 = (
        ('\\True Để biết số lần xuất hiện mặt ngửa khi tung đồng xu $%d$ lần, cần thực hiện phương pháp làm thí nghiệm' % n_toss,
         'Đúng. Gieo đồng xu và ghi kết quả từng lần là phương pháp làm thí nghiệm.'),
        ('Để biết số lần xuất hiện mặt ngửa khi tung đồng xu $%d$ lần, ta lập phiếu hỏi bạn bè' % n_toss,
         'Sai. Kết quả tung đồng xu ngẫu nhiên phải thu thập bằng cách làm thí nghiệm trực tiếp.'),
    )
    p2 = (
        ('\\True Tra cứu dãy $50$ số nguyên tố đầu tiên trong sách giáo khoa toán là thu thập dữ liệu từ nguồn có sẵn',
         'Đúng. Lấy thông tin từ sách báo, trang web đã có sẵn là thu thập từ nguồn có sẵn.'),
        ('Tra cứu dãy số liệu có sẵn trên sách giáo khoa thuộc phương pháp làm thí nghiệm',
         'Sai. Đây là thu thập dữ liệu từ nguồn có sẵn.'),
    )
    p3 = (
        ('\\True Để thống kê số lượng từng loại góc (nhọn, vuông, tù) xuất hiện trên một hình vẽ cho trước, ta dùng phương pháp quan sát và kiểm đếm',
         'Đúng. Quan sát trực tiếp hình vẽ (có thể kết hợp ê ke) và đếm là phương pháp phù hợp.'),
        ('Lập phiếu hỏi là cách duy nhất để thu thập mọi loại dữ liệu thống kê',
         'Sai. Có nhiều cách thu thập dữ liệu khác nhau như quan sát, làm thí nghiệm, thu thập từ nguồn có sẵn.'),
    )
    p4 = (
        ('\\True Để lấy ý kiến lựa chọn $1$ trong $4$ phương án của $40$ người tham gia khảo sát, nên dùng phương pháp lập phiếu hỏi',
         'Đúng. Khảo sát ý kiến cá nhân phù hợp nhất với phương pháp lập phiếu hỏi.'),
        ('Quan sát trực tiếp suy nghĩ của người khác mà không hỏi là cách tốt nhất để khảo sát ý kiến lựa chọn',
         'Sai. Muốn biết ý kiến lựa chọn của từng người, cần phát phiếu hỏi hoặc phỏng vấn.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
