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

def bt_dang9_p2_b3_c4_hh7(self):
    # Dạng 9: Khai thác góc kề bù trên tia đối của cạnh đáy tam giác
    ab = random.choice([6, 7, 8, 9])
    bm = random.choice([3, 4, 5])
    goc_b = random.choice([50, 55, 60, 65])
    goc_abm = 180 - goc_b

    tikz_hinh = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (A) at (0,2.4);'
        '\\coordinate (B) at (-1.5,0);'
        '\\coordinate (C) at (1.5,0);'
        '\\coordinate (M) at (-3.2,0);'
        '\\coordinate (N) at (3.2,0);'
        '\\coordinate (H) at (-2.1,1.0);'
        '\\coordinate (K) at (2.1,1.0);'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(N) (A)--(M) (A)--(N) (B)--(H) (C)--(K);'
        '\\fill (A) circle (1pt) node[above] {$A$};'
        '\\fill (B) circle (1pt) node[below] {$B$};'
        '\\fill (C) circle (1pt) node[below] {$C$};'
        '\\fill (M) circle (1pt) node[below] {$M$};'
        '\\fill (N) circle (1pt) node[below] {$N$};'
        '\\fill (H) circle (1pt) node[above left] {$H$};'
        '\\fill (K) circle (1pt) node[above right] {$K$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác $ABC$ có $AB = AC = %s\\text{ cm}$ và $\\widehat{ABC} = \\widehat{ACB} = %s^\\circ$. Trên tia đối của tia $BC$ lấy điểm $M$, trên tia đối của tia $CB$ lấy điểm $N$ sao cho $BM = CN = %s\\text{ cm}$. Kẻ $BH \\perp AM$ tại $H$ và $CK \\perp AN$ tại $K$.%s'
        % (ab, goc_b, bm, tikz_hinh)
    )

    # Ý 1 (Nhận biết)
    nb_da_1_d = '\\True $\\widehat{ABM} = \\widehat{ACN} = %s^\\circ$ vì cùng kề bù với hai góc bằng nhau' % goc_abm
    nb_da_1_s = '$\\widehat{ABM} = \\widehat{ACN} = %s^\\circ$ vì là hai góc đối đỉnh' % goc_b
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        'Ta có $\\widehat{ABM} + \\widehat{ABC} = 180^\\circ$ (hai góc kề bù) nên $\\widehat{ABM} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\ '
        'Tương tự $\\widehat{ACN} = 180^\\circ - \\widehat{ACB} = %s^\\circ$, do đó $\\widehat{ABM} = \\widehat{ACN} = %s^\\circ$.'
        % (goc_b, goc_abm, goc_abm, goc_abm)
    )
    list_nb_2 = [loigiai_nb_1]

    # Ý 2 (Thông hiểu)
    th_da_1_d = '\\True $\\triangle ABM = \\triangle ACN$ theo trường hợp cạnh - góc - cạnh'
    th_da_1_s = '$\\triangle ABM = \\triangle ACN$ theo trường hợp góc - cạnh - góc'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        'Xét $\\triangle ABM$ và $\\triangle ACN$ có $AB = AC = %s\\text{ cm}$, $\\widehat{ABM} = \\widehat{ACN} = %s^\\circ$, $BM = CN = %s\\text{ cm}$.\\\\ '
        'Vậy $\\triangle ABM = \\triangle ACN$ (c.g.c).'
        % (ab, goc_abm, bm)
    )
    list_th_2 = [loigiai_th_1]

    # Ý 3 (Vận dụng)
    vd_da_1_d = '\\True $\\triangle AMC = \\triangle ANB$ theo trường hợp cạnh - góc - cạnh'
    vd_da_1_s = '$\\triangle AMC = \\triangle ANB$ theo trường hợp góc - cạnh - góc'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        'Từ $\\triangle ABM = \\triangle ACN$ suy ra $AM = AN$ và $\\widehat{AMB} = \\widehat{ANC}$.\\\\ '
        'Mặt khác $MC = MB + BC = CN + BC = NB$. Xét $\\triangle AMC$ và $\\triangle ANB$ có $AM = AN$, $\\widehat{AMC} = \\widehat{ANB}$, $MC = NB$. Vậy $\\triangle AMC = \\triangle ANB$ (c.g.c).'
    )
    list_vd_2 = [loigiai_vd_1]

    # Ý 4 (Vận dụng cao)
    vdc_da_1_d = '\\True Độ dài hai đoạn thẳng $BH$ và $CK$ bằng nhau'
    vdc_da_1_s = 'Đoạn thẳng $BH$ luôn dài hơn đoạn thẳng $CK$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        'Xét hai tam giác vuông $BHM$ và $CKN$ có $\\widehat{BHM} = \\widehat{CKN} = 90^\\circ$, $BM = CN$, $\\widehat{BMH} = \\widehat{CNK}$ (chứng minh trên).\\\\ '
        'Suy ra $\\widehat{HBM} = \\widehat{KCN}$ (cùng phụ với hai góc bằng nhau). Do đó $\\triangle BHM = \\triangle CKN$ (g.c.g), suy ra $BH = CK$.'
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
