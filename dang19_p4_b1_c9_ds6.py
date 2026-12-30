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


def bt_dang19_p4_b1_c9_ds6(self):
    n_tot = random.choice([40, 50])
    xm = random.randint(20, 26)
    oto = random.randint(5, 9)
    xd = random.randint(3, 6)
    other = n_tot - xm - oto - xd
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=1pt] (0,0) rectangle (8.4,2.8);\n'
        '\\node[above] at (4.2,2.2) {\\textbf{PHIẾU HỎI KHẢO SÁT}};\n'
        '\\node[right] at (0.3,1.7) {Thầy/cô thường đi làm bằng phương tiện gì?};\n'
        '\\draw[line width=1pt] (0.4,1.15) rectangle (0.65,1.4); \\node[right] at (0.75,1.28) {Xe máy};\n'
        '\\draw[line width=1pt] (2.4,1.15) rectangle (2.65,1.4); \\node[right] at (2.75,1.28) {Ô tô};\n'
        '\\draw[line width=1pt] (4.3,1.15) rectangle (4.55,1.4); \\node[right] at (4.65,1.28) {Xe đạp};\n'
        '\\draw[line width=1pt] (0.4,0.45) rectangle (0.65,0.7); \\node[right] at (0.75,0.58) {Đi bộ};\n'
        '\\draw[line width=1pt] (2.4,0.45) rectangle (2.65,0.7); \\node[right] at (2.75,0.58) {Phương tiện khác};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Để thu thập dữ liệu về phương tiện đến trường của $%d$ thầy, cô giáo trong trường, một nhóm học sinh thiết kế mẫu phiếu hỏi minh họa như hình dưới đây:\\\\\n%s\n'
        'Kết quả thu phiếu cho thấy có $%d$ thầy/cô đi xe máy, $%d$ thầy/cô đi ô tô, $%d$ thầy/cô đi xe đạp, số còn lại đi bộ hoặc dùng phương tiện khác.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì sao trong phiếu hỏi cần đưa thêm ô ``Phương tiện khác\'\'? Dữ liệu ghi tên các phương tiện thu được có phải là số liệu không?\n'
        '\\item Tính số thầy, cô giáo đi bộ hoặc dùng phương tiện khác và cho biết phương tiện nào phổ biến nhất, chiếm bao nhiêu phần trăm?\n'
        '\\end{enumEX}'
    ) % (n_tot, tikz, xm, oto, xd)
    pct_xm = _fmt_dec((Decimal(xm * 100) / Decimal(n_tot)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Việc thêm ô ``Phương tiện khác\'\' giúp phiếu hỏi bao quát hết mọi trường hợp thực tế (như đi xe buýt, xe ôm, đi nhờ...) để người trả lời không bị thiếu lựa chọn.\\\\\n'
        'Tên các phương tiện (xe máy, ô tô, xe đạp...) là dữ liệu không phải là số; chỉ có số lượng thầy, cô giáo đi từng loại phương tiện mới là số liệu.\n'
        '\\item Số thầy, cô giáo đi bộ hoặc dùng phương tiện khác là: $%d - (%d + %d + %d) = %d$ (người).\\\\\n'
        'Phương tiện phổ biến nhất là xe máy ($%d$ người), chiếm tỉ lệ: $\\dfrac{%d}{%d} \\cdot 100\\%% = %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (n_tot, xm, oto, xd, other, xm, xm, n_tot, pct_xm)
    return _p4_wrap(noidungcauhoi, loigiai)
