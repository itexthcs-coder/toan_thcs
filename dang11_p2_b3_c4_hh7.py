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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang11_p2_b3_c4_hh7(self):
    # Dạng 11: Phát hiện và sửa chữa sai lầm khi áp dụng trường hợp c.g.c
    goc_b = random.choice([35, 40, 45, 50])
    goc_a = random.choice([60, 65, 70, 75])
    goc_c = 180 - goc_b - goc_a

    tikz_hinh = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (B) at (0,0);'
        '\\coordinate (C) at (3.2,0);'
        '\\coordinate (A) at (1.0,2.2);'
        '\\coordinate (E) at (4.8,0);'
        '\\coordinate (F) at (8.0,0);'
        '\\coordinate (D) at (5.8,2.2);'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (D)--(E)--(F)--cycle;'
        '\\fill (A) circle (1pt) node[above] {$A$};'
        '\\fill (B) circle (1pt) node[below left] {$B$};'
        '\\fill (C) circle (1pt) node[below right] {$C$};'
        '\\fill (D) circle (1pt) node[above] {$D$};'
        '\\fill (E) circle (1pt) node[below left] {$E$};'
        '\\fill (F) circle (1pt) node[below right] {$F$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Bạn Minh xét hai tam giác $ABC$ và $DEF$ có $AB = DE$, $AC = DF$ và $\\widehat{B} = \\widehat{E} = %s^\\circ$. Từ đó Minh khẳng định: "$\\triangle ABC = \\triangle DEF$ theo trường hợp cạnh - góc - cạnh".%s'
        % (goc_b, tikz_hinh)
    )

    # Ý 1 (Nhận biết)
    nb_da_1_d = '\\True Khẳng định của bạn Minh là chưa chính xác'
    nb_da_1_s = 'Khẳng định của bạn Minh là hoàn toàn chính xác'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        'Khẳng định của bạn Minh là sai vì hai tam giác mới có hai cặp cạnh bằng nhau và một cặp góc bằng nhau không nằm xen giữa hai cặp cạnh đó.'
    )
    list_nb_2 = [loigiai_nb_1]

    # Ý 2 (Thông hiểu)
    th_da_1_d = '\\True Lý do lập luận của Minh sai là vì $\\widehat{B}$ không phải là góc xen giữa hai cạnh $AB$ và $AC$'
    th_da_1_s = 'Lý do lập luận của Minh sai là vì thiếu điều kiện $BC = EF$ để áp dụng trường hợp góc - cạnh - góc'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        'Trong $\\triangle ABC$, góc xen giữa hai cạnh $AB$ và $AC$ phải là góc $A$ ($\\widehat{BAC}$), còn $\\widehat{B}$ là góc đối diện cạnh $AC$.'
    )
    list_th_2 = [loigiai_th_1]

    # Ý 3 (Vận dụng)
    vd_da_1_d = '\\True Để kết luận $\\triangle ABC = \\triangle DEF$ theo trường hợp c.g.c, cần thay điều kiện $\\widehat{B} = \\widehat{E}$ bằng điều kiện $\\widehat{A} = \\widehat{D}$'
    vd_da_1_s = 'Để kết luận $\\triangle ABC = \\triangle DEF$ theo trường hợp c.g.c, cần thay điều kiện $\\widehat{B} = \\widehat{E}$ bằng điều kiện $\\widehat{C} = \\widehat{F}$'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        'Khi có $AB = DE$, $\\widehat{A} = \\widehat{D}$ (góc xen giữa) và $AC = DF$ thì hai tam giác $ABC$ và $DEF$ bằng nhau theo trường hợp cạnh - góc - cạnh.'
    )
    list_vd_2 = [loigiai_vd_1]

    # Ý 4 (Vận dụng cao)
    vdc_da_1_d = '\\True Nếu giữ nguyên giả thiết của Minh và bổ sung thêm điều kiện $\\widehat{C} = \\widehat{F} = %s^\\circ$ thì $\\triangle ABC = \\triangle DEF$ theo trường hợp góc - cạnh - góc' % goc_c
    vdc_da_1_s = 'Nếu giữ nguyên giả thiết của Minh và bổ sung thêm điều kiện $\\widehat{C} = \\widehat{F} = %s^\\circ$ thì vẫn chưa đủ điều kiện kết luận hai tam giác bằng nhau' % goc_c
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        'Khi $\\widehat{B} = \\widehat{E} = %s^\\circ$ và $\\widehat{C} = \\widehat{F} = %s^\\circ$, ta tính được $\\widehat{A} = \\widehat{D} = 180^\\circ - %s^\\circ - %s^\\circ = %s^\\circ$.\\\\ '
        'Xét $\\triangle ABC$ và $\\triangle DEF$ có $\\widehat{A} = \\widehat{D}$, $AB = DE$, $\\widehat{B} = \\widehat{E}$. Vậy $\\triangle ABC = \\triangle DEF$ (g.c.g).'
        % (goc_b, goc_c, goc_b, goc_c, goc_a)
    )
    list_vdc_2 = [loigiai_vdc_1]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)

        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)

        if 1 <= true_count <= 3:
            break

    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

    combined_nb = list(zip(list_nb_1, list_nb_2))
    combined_th = list(zip(list_th_1, list_th_2))
    combined_vd = list(zip(list_vd_1, list_vd_2))
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))

    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers_nb[0]) + '}\n' +
               '{' + str(shuffled_answers_th[0]) + '}\n' +
               '{' + str(shuffled_answers_vd[0]) + '}\n' +
               '{' + str(shuffled_answers_vdc[0]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
