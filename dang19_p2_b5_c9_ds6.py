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

def bt_dang19_p2_b5_c9_ds6(self):
    noidungcauhoi = 'Xét hai trò chơi thực tế đơn giản: (1) Hai bạn An và Bình chơi oẳn-tù-tì (mỗi người ra Búa, Kéo hoặc Giấy); (2) Chọn ngẫu nhiên $1$ trong $3$ ô cửa bí mật, phía sau đặt $1$ mô hình xe hơi và $2$ thú bông. Xét tính đúng sai của các khẳng định sau:'
    p1 = (
        ('\\True Trong mỗi ván oẳn-tù-tì, tập hợp các kết quả có thể bạn An ra là $\\{\\text{Búa}; \\text{Kéo}; \\text{Giấy}\\}$',
         'Đúng. Mỗi người chơi đều có $3$ lựa chọn có thể là Búa, Kéo hoặc Giấy.'),
        ('Trong mỗi ván oẳn-tù-tì, bạn An chỉ có $2$ kết quả có thể ra là thắng hoặc thua',
         'Sai. Kết quả hành động của An là Búa, Kéo hoặc Giấy; còn kết cuộc ván đấu giữa hai bạn mới có thể là thắng, hòa hoặc thua.'),
    )
    p2 = (
        ('\\True Nếu An ra Kéo thì sự kiện ``An thắng ván này\'\' xảy ra khi và chỉ khi Bình ra Giấy',
         'Đúng. Theo luật oẳn-tù-tì: Kéo thắng Giấy, hòa Kéo và thua Búa.'),
        ('Nếu An ra Búa và Bình ra Giấy thì sự kiện ``An thắng ván này\'\' xảy ra',
         'Sai. Giấy thắng Búa nên trong trường hợp này Bình thắng (An thua).'),
    )
    p3 = (
        ('\\True Ở trò chơi $3$ ô cửa bí mật, tập hợp các kết quả có thể về phần thưởng nhận được gồm $2$ loại: mô hình xe hơi hoặc thú bông',
         'Đúng. Sau $3$ ô cửa chỉ có $2$ loại phần thưởng là mô hình xe hơi và thú bông.'),
        ('Ở trò chơi $3$ ô cửa bí mật, người chơi luôn chắc chắn $100\\%$ mở trúng ô có mô hình xe hơi ngay từ lần đầu chọn ngẫu nhiên',
         'Sai. Không thể đoán chắc chắn trước khi mở ô cửa.'),
    )
    p4 = (
        ('\\True Sự kiện ``Hai bạn hòa nhau trong một ván oẳn-tù-tì\'\' xảy ra khi hai bạn ra cùng một lựa chọn (cùng Búa, cùng Kéo hoặc cùng Giấy)',
         'Đúng. Có $3$ trường hợp để hai bạn hòa nhau là (Búa; Búa), (Kéo; Kéo), (Giấy; Giấy).'),
        ('Nếu một bạn ra Búa thì không bao giờ có thể xảy ra kết quả hòa',
         'Sai. Nếu bạn còn lại cũng ra Búa thì ván đó hòa.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
