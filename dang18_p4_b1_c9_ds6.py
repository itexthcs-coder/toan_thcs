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


def bt_dang18_p4_b1_c9_ds6(self):
    v1 = random.randint(18, 28)
    v2 = random.randint(22, 34)
    v3 = random.randint(15, 25)
    tot_v = v1 + v2 + v3
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (-2.6,0.7)--(-0.7,0.7)--(-0.7,2.4);\n'
        '\\draw[line width=1pt] (2.6,0.7)--(0.7,0.7)--(0.7,2.4);\n'
        '\\draw[line width=1pt] (-2.6,-0.7)--(-0.7,-0.7)--(-0.7,-2.4);\n'
        '\\draw[line width=1pt] (2.6,-0.7)--(0.7,-0.7)--(0.7,-2.4);\n'
        '\\draw[line width=1pt, dashed] (-2.4,0)--(2.4,0);\n'
        '\\draw[line width=1pt, dashed] (0,-2.2)--(0,2.2);\n'
        '\\fill (0.95,0.95) circle (1.5pt) node[above right] {Máy quay};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    vals = [('Xe máy', v1), ('Xe đạp điện', v2), ('Ô tô', v3)]
    mx_nm, mx_v = max(vals, key=lambda t: t[1])
    pct = _fmt_dec((Decimal(mx_v * 100) / Decimal(tot_v)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    noidungcauhoi = (
        'Người ta muốn thống kê số người tham gia giao thông vượt đèn đỏ trong một ngày tại một ngã tư (như sơ đồ minh họa bên dưới). Có hai ý kiến đề xuất cách thu thập dữ liệu:\\\\\n'
        '- Ý kiến $1$: Đứng hỏi trực tiếp những người đi qua xem họ có vượt đèn đỏ không.\\\\\n'
        '- Ý kiến $2$: Đặt máy quay quan sát tại ngã tư để đếm số lượt vượt đèn đỏ.\\\\\n%s\n'
        'Sau khi áp dụng cách hợp lí trong một buổi sáng, bộ phận thống kê ghi nhận được $%d$ lượt xe máy, $%d$ lượt xe đạp điện và $%d$ lượt ô tô vượt đèn đỏ.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Theo em, ý kiến nào tốt hơn? Vì sao?\n'
        '\\item Lập bảng thống kê số lượt vượt đèn đỏ theo loại phương tiện trong buổi sáng đó và tính xem loại phương tiện nào chiếm tỉ lệ cao nhất (làm tròn phần trăm đến chữ số thập phân thứ nhất).\n'
        '\\end{enumEX}'
    ) % (tikz, v1, v2, v3)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Ý kiến $2$ (đặt máy quay quan sát tại ngã tư) tốt hơn. Vì vượt đèn đỏ là hành vi vi phạm, nếu hỏi trực tiếp (Ý kiến $1$) thì người vi phạm thường ngại bị phê bình hoặc xử phạt nên dễ trả lời không đúng sự thật; đặt máy quay cho dữ liệu khách quan và chính xác hơn.\n'
        '\\item Bảng thống kê buổi sáng:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Phương tiện & Xe máy & Xe đạp điện & Ô tô & Tổng cộng \\\\\n'
        '\\hline\n'
        'Số lượt & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Loại phương tiện chiếm tỉ lệ cao nhất là %s với $%d$ lượt, chiếm $\\dfrac{%d}{%d} \\cdot 100\\%% \\approx %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (v1, v2, v3, tot_v, mx_nm, mx_v, mx_v, tot_v, pct)
    return _p4_wrap(noidungcauhoi, loigiai)
