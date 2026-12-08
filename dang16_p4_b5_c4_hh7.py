# -*- coding: utf-8 -*-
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
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

def bt_dang16_p4_b5_c4_hh7(self):
    # Dạng 16 (Ứng dụng thực tế): Quy hoạch vị trí trạm bơm nước dùng chung cho hai thôn
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        ab_int = random.choice([12, 14, 16, 18, 20, 24])
        ab_str = ('%s,%s' % (ab_int // 10, ab_int % 10))

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (d1) at (-0.8,0);\n'
            '\\coordinate (d2) at (5.6,0);\n'
            '\\coordinate (A) at (1.0,2.2);\n'
            '\\coordinate (B) at (3.8,1.4);\n'
            '\\coordinate (O) at (2.4,1.8);\n'
            '\\coordinate (M) at (1.88,0);\n'
            '\\coordinate (t1) at (2.6,2.5);\n'
            '\\draw[line width=1pt] (d1)--(d2) (A)--(B) (M)--(A) (M)--(B);\n'
            '\\draw[line width=1pt, dashed] (M)--(t1);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (O) circle (1pt) node[above right] {$O$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\node[right] at (d2) {$d$};\n'
            '\\node[right] at (t1) {$\\Delta$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Bài toán thực tế} & \\textbf{Mô hình hình học} & \\textbf{Công cụ / Tính chất áp dụng} \\\\ \\hline\n'
            'Hai thôn $A, B$ & Hai điểm phân biệt $A, B$ & Đoạn thẳng $AB = %s\\text{ km}$ \\\\ \\hline\n'
            'Bờ kênh thẳng & Đường thẳng $d$ & Trạm bơm $M \\in d$ \\\\ \\hline\n'
            'Đường ống bằng nhau ($MA = MB$) & $M$ cách đều hai mút $A, B$ & $M$ là giao điểm của $d$ và trung trực $\\Delta$ của $AB$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % ab_str

        noidungcauhoi = (
            'Hai thôn $A$ và $B$ nằm cùng một phía đối với một con kênh thẳng $d$ (khoảng cách từ $A$ và $B$ đến kênh không bằng nhau). '
            'Chính quyền địa phương muốn đặt một trạm bơm nước $M$ nằm ngay trên bờ kênh $d$ sao cho đường ống dẫn nước từ trạm bơm $M$ đến hai thôn $A$ và $B$ có độ dài bằng nhau để đảm bảo áp lực nước cân bằng.\\\\*\n'
            'a) Em hãy trình bày cách xác định vị trí điểm $M$ trên bản đồ bằng thước thẳng và compa, đồng thời giải thích cơ sở hình học của cách làm này.\\\\*\n'
            'b) Biết hai thôn cách nhau $AB = %s\\text{ km}$ và tại trạm bơm $M$, đường ống $MA$ tạo với đường trung trực $\\Delta$ của đoạn thẳng $AB$ một góc $30^\\circ$. '
            'Hãy chứng minh tam giác $MAB$ đều và tính độ dài đường ống dẫn nước từ trạm bơm đến mỗi thôn.\n%s'
        ) % (ab_str, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item \\textbf{Cách dựng hình:} Dùng thước thẳng và compa dựng đường trung trực $\\Delta$ của đoạn thẳng $AB$ (lấy $A$ và $B$ làm tâm, vẽ hai cung tròn có cùng bán kính lớn hơn $\\frac{AB}{2}$ cắt nhau tại hai điểm; đường thẳng đi qua hai giao điểm này chính là $\\Delta$). '
            'Giao điểm $M$ của đường thẳng $\\Delta$ với bờ kênh $d$ là vị trí cần đặt trạm bơm.\\\\*\n'
            '\\textbf{Giải thích:} Vì $M$ nằm trên đường trung trực $\\Delta$ của đoạn thẳng $AB$ nên $M$ cách đều hai mút $A$ và $B$, tức là $MA = MB$. '
            'Do đó chiều dài đường ống từ trạm bơm $M$ đến hai thôn $A$ và $B$ bằng nhau.\n'
            '\\item Gọi $O$ là giao điểm của đường trung trực $\\Delta$ và đoạn thẳng $AB$, suy ra $\\Delta \\perp AB$ tại $O$ và $O$ là trung điểm của $AB$.\\\\*\n'
            'Theo giả thiết, $\\widehat{AMO} = 30^\\circ$. Trong tam giác vuông $MOA$ (vuông tại $O$), ta có:\\\\*\n'
            '$\\widehat{MAO} = 90^\\circ - \\widehat{AMO} = 90^\\circ - 30^\\circ = 60^\\circ$.\\\\*\n'
            'Mặt khác, tam giác $MAB$ có $MA = MB$ nên cân tại $M$, lại có $\\widehat{MAB} = 60^\\circ$ nên tam giác $MAB$ là tam giác đều.\\\\*\n'
            'Vậy khoảng cách từ trạm bơm đến mỗi thôn là: $MA = MB = AB = %s\\text{ km}$.\n'
            '\\end{enumEX}'
        ) % (bang_tom_tat, ab_str)

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
