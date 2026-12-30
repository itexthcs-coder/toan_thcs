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


def bt_dang18_p4_b6_c8_hh6(self):
    ang1 = random.choice([28, 32, 36])
    ang2 = random.choice([14, 16, 18])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (2.4,0);\n'
        '\\coordinate (M) at (1.2,0);\n'
        '\\coordinate (P) at (1.2,-2.2);\n'
        '\\coordinate (Q) at (3.6,-2.0);\n'
        '\\draw[line width=1pt] (-0.8,0)--(4.4,0);\n'
        '\\draw[line width=1pt, dashed] (A)--(P)--(B);\n'
        '\\draw[line width=1pt, dashed] (A)--(Q)--(B);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$};\n'
        '\\fill (P) circle (1pt) node[below] {$P$};\n'
        '\\fill (Q) circle (1pt) node[below] {$Q$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Trong một pha đá phạt bóng đá trước khung thành có hai cột dọc tại $A$ và $B$, thủ môn đứng tại điểm $M$ nằm giữa $A$ và $B$ (như sơ đồ dưới đây). Biết góc sút ở vị trí chính diện $P$ là $\\widehat{APB} = %d^\\circ$ và góc sút ở vị trí lệch biên $Q$ là $\\widehat{AQB} = %d^\\circ$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy so sánh hai góc sút tại $P$ và $Q$, tính xem góc sút nào rộng hơn bao nhiêu độ và cho biết cả hai góc sút thuộc loại góc nào.\n'
        '\\item Điểm $M$ có nằm trong góc sút $\\widehat{APB}$ không? Khi cầu thủ đứng ngay tại $M$ trên vạch cầu môn, hai tia $MA$ và $MB$ tạo thành góc gì và có số đo bằng bao nhiêu độ?\n'
        '\\end{enumEX}'
    ) % (ang1, ang2, tikz)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $%d^\\circ > %d^\\circ$ nên góc sút tại chính diện $P$ rộng hơn góc sút tại $Q$ ($\\widehat{APB} > \\widehat{AQB}$), rộng hơn đúng $%d^\\circ - %d^\\circ = %d^\\circ$.\\\\\n'
        'Do cả hai số đo đều nhỏ hơn $90^\\circ$ nên cả hai góc sút đều là góc nhọn.\n'
        '\\item Vì $M$ nằm giữa hai điểm $A, B$ thuộc hai cạnh $PA, PB$ của góc $\\widehat{APB}$ nên điểm $M$ nằm trong góc $\\widehat{APB}$.\\\\\n'
        'Khi đứng tại $M$ nằm giữa $A$ và $B$, hai tia $MA$ và $MB$ là hai tia đối nhau nên tạo thành góc bẹt $\\widehat{AMB}$ có số đo bằng $180^\\circ$.\n'
        '\\end{enumEX}'
    ) % (ang1, ang2, ang1, ang2, ang1 - ang2)
    return _p4_wrap(noidungcauhoi, loigiai)
