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

def bt_dang12_p2_b2_c3_hh7(self):
    # Dạng 12: Thực hành vẽ đường thẳng song song bằng thước và êke (Vận dụng)
    goc_eke = random.choice([30, 60])
    goc_khac = 90 - goc_eke

    tikz = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (A1) at (0,0);'
        '\\coordinate (A2) at (5,0);'
        '\\coordinate (B1) at (0,2);'
        '\\coordinate (B2) at (5,2);'
        '\\coordinate (N) at (1.5,0);'
        '\\coordinate (M) at (2.8,2);'
        '\\coordinate (C1) at (0.85,-1);'
        '\\coordinate (C2) at (3.45,3);'
        '\\draw[line width=1pt] (A1)--(A2) node[right] {$a$};'
        '\\draw[line width=1pt] (B1)--(B2) node[right] {$b$};'
        '\\draw[line width=1pt, dashed] (C1)--(C2);'
        '\\fill (M) circle (1pt) node[above left] {$M$};'
        '\\fill (N) circle (1pt) node[below right] {$N$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Học sinh An thực hành vẽ đường thẳng $b$ đi qua điểm $M$ nằm ngoài đường thẳng $a$ sao cho $b // a$ bằng thước thẳng và êke có góc nhọn $%s^\\circ$ như hình vẽ. %s'''
        % (goc_eke, tikz)
    )

    nb_da_1_d = '\\True Bước đầu tiên, An dùng êke vẽ đường thẳng cắt $a$ tại $N$ và đi qua $M$ tạo với $a$ góc nhọn $%s^\\circ$' % (goc_eke)
    nb_da_1_s = 'Bước đầu tiên, An vẽ đường thẳng đi qua $M$ và song song ngay với $a$ không cần cát tuyến'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        '''Theo quy trình thực hành trong bài học, trước tiên ta đặt cạnh của êke trùng với đường thẳng $a$ và vạch đường thẳng đi qua $M$ cắt $a$ tại $N$ tạo với $a$ một góc nhọn bằng $%s^\\circ$.'''
        % (goc_eke)
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Tiếp theo, An dịch chuyển êke dọc theo đường thẳng $MN$ để vẽ đường thẳng $b$ qua $M$ tạo cặp góc đồng vị bằng $%s^\\circ$' % (goc_eke)
    th_da_1_s = 'Tiếp theo, An dịch chuyển êke dọc theo đường thẳng $MN$ để vẽ đường thẳng $b$ qua $M$ tạo cặp góc đồng vị bằng $90^\\circ$'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        '''Khi trượt êke dọc theo đường thẳng $MN$ sao cho đỉnh góc $%s^\\circ$ trùng với $M$, ta vạch được đường thẳng $b$ tạo với $MN$ một góc đồng vị đúng bằng $%s^\\circ$, từ đó suy ra $b // a$.'''
        % (goc_eke, goc_eke)
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Nếu An vô tình dùng góc $%s^\\circ$ của êke ở bước thứ hai (cùng vị trí đồng vị) thì đường thẳng vẽ được sẽ cắt đường thẳng $a$' % (goc_khac)
    vd_da_1_s = 'Nếu An vô tình dùng góc $%s^\\circ$ của êke ở bước thứ hai (cùng vị trí đồng vị) thì đường thẳng vẽ được vẫn song song với $a$' % (goc_khac)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        '''Nếu ở bước hai dùng góc $%s^\\circ$ thay vì $%s^\\circ$ thì hai góc ở vị trí đồng vị có số đo khác nhau ($%s^\\circ \\neq %s^\\circ$), do đó đường thẳng vẽ được không song song với $a$ mà sẽ cắt $a$.'''
        % (goc_khac, goc_eke, goc_khac, goc_eke)
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Dù dùng góc $30^\\circ$, góc $60^\\circ$ hay góc $90^\\circ$ của êke đúng quy trình thì chỉ vẽ được duy nhất một đường thẳng $b$ đi qua $M$ và song song với $a$'
    vdc_da_1_s = 'Tùy theo việc chọn góc $30^\\circ$ hay góc $60^\\circ$ của êke mà ta vẽ được hai đường thẳng phân biệt cùng đi qua $M$ và song song với $a$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        '''Qua một điểm $M$ nằm ngoài đường thẳng $a$, chỉ có duy nhất một đường thẳng song song với $a$. Việc chọn góc $30^\\circ$, $60^\\circ$ hay $90^\\circ$ của êke chỉ là các cách dựng khác nhau để xác định chính xác đường thẳng duy nhất đó.'''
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
