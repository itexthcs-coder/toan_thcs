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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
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

def bt_dang16_p2_b2_c3_hh7(self):
    # Dạng 16: Ứng dụng thực tế - Quy hoạch giao thông đô thị (Thông hiểu)
    goc_nhon = random.choice([55, 60, 62, 65, 70])
    goc_tu = 180 - goc_nhon
    tong_slt = 2 * goc_nhon

    tikz = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (A1) at (0,2.2);'
        '\\coordinate (A2) at (5.5,2.2);'
        '\\coordinate (B1) at (0,0);'
        '\\coordinate (B2) at (5.5,0);'
        '\\coordinate (C1) at (1.5,3.2);'
        '\\coordinate (C2) at (4,-1);'
        '\\draw[line width=1pt] (A1)--(A2) node[right] {Phố Hoa Đào};'
        '\\draw[line width=1pt] (B1)--(B2) node[right] {Phố Hoa Mai};'
        '\\coordinate (A) at (intersection of A1--A2 and C1--C2);'
        '\\coordinate (B) at (intersection of B1--B2 and C1--C2);'
        '\\draw[line width=1pt] (C1)--(C2) node[below right] {Đại lộ Hùng Vương};'
        '\\fill (A) circle (1pt);'
        '\\fill (B) circle (1pt);'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Trên bản đồ quy hoạch giao thông một khu dân cư như hình vẽ, đại lộ Hùng Vương cắt hai con phố song song với nhau là phố Hoa Đào và phố Hoa Mai. Góc nhọn tạo bởi đại lộ Hùng Vương và phố Hoa Đào đo được là $%s^\\circ$. %s'''
        % (goc_nhon, tikz)
    )

    nb_da_1_d = '\\True Góc nhọn tạo bởi đại lộ Hùng Vương và phố Hoa Mai (ở vị trí đồng vị) cũng bằng $%s^\\circ$' % (goc_nhon)
    nb_da_1_s = 'Góc nhọn tạo bởi đại lộ Hùng Vương và phố Hoa Mai (ở vị trí đồng vị) bằng $%s^\\circ$' % (goc_tu)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        '''Vì phố Hoa Đào và phố Hoa Mai song song với nhau nên hai góc nhọn ở vị trí đồng vị tạo bởi đại lộ Hùng Vương với hai con phố này bằng nhau và cùng bằng $%s^\\circ$.'''
        % (goc_nhon)
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Hai góc nhọn ở vị trí so le trong tạo bởi đại lộ Hùng Vương với hai con phố trên có tổng bằng $%s^\\circ$' % (tong_slt)
    th_da_1_s = 'Hai góc nhọn ở vị trí so le trong tạo bởi đại lộ Hùng Vương với hai con phố trên có tổng bằng $180^\\circ$'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        '''Hai góc nhọn ở vị trí so le trong tạo bởi đại lộ Hùng Vương với hai phố song song bằng nhau và cùng bằng $%s^\\circ$. Do đó tổng số đo của chúng bằng $%s^\\circ + %s^\\circ = %s^\\circ$.'''
        % (goc_nhon, goc_nhon, goc_nhon, tong_slt)
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Nếu mở thêm một tuyến đường sắt vuông góc với phố Hoa Đào thì tuyến đường sắt đó cũng vuông góc với phố Hoa Mai'
    vd_da_1_s = 'Nếu mở thêm một tuyến đường sắt vuông góc với phố Hoa Đào thì tuyến đường sắt đó sẽ cắt phố Hoa Mai theo một góc $%s^\\circ$' % (goc_nhon)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        '''Vì hai con phố song song với nhau nên nếu tuyến đường sắt vuông góc với phố Hoa Đào (tạo góc $90^\\circ$) thì cũng tạo với phố Hoa Mai cặp góc đồng vị bằng $90^\\circ$, tức là vuông góc với phố Hoa Mai.'''
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Góc tù tạo bởi đại lộ Hùng Vương và phố Hoa Mai có số đo bằng $%s^\\circ$' % (goc_tu)
    vdc_da_1_s = 'Góc tù tạo bởi đại lộ Hùng Vương và phố Hoa Mai có số đo bằng $%s^\\circ$' % (goc_tu + 10)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        '''Góc tù tạo bởi đại lộ Hùng Vương và phố Hoa Mai kề bù với góc nhọn $%s^\\circ$ nên có số đo bằng $180^\\circ - %s^\\circ = %s^\\circ$.'''
        % (goc_nhon, goc_nhon, goc_tu)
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

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn\n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{\n'
               '\\begin{enumEX}[a)]{1}\n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
