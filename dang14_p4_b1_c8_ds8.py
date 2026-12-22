# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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

def bt_dang14_p4_b1_c8_ds8(self):
    # Dạng 14: Thực đơn dinh dưỡng - Combo món ăn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        all_mains = [
            ('Phở bò', 'P'),
            ('Bún chả', 'B'),
            ('Bánh mì', 'M'),
            ('Xôi xéo', 'X'),
            ('Cháo gà', 'G')
        ]
        caff_drinks = [('Trà đá', 'T'), ('Cà phê', 'F'), ('Trà sữa', 'L')]
        noncaff_drinks = [('Sữa đậu nành', 'S'), ('Nước cam', 'C'), ('Nước ép táo', 'A')]

        n_main = random.choice([3, 4])
        chosen_mains = random.sample(all_mains, n_main)
        n_noncaff = random.choice([2, 3])
        n_caff = random.choice([1, 2])
        chosen_noncaff = random.sample(noncaff_drinks, n_noncaff)
        chosen_caff = random.sample(caff_drinks, n_caff)
        chosen_drinks = chosen_noncaff + chosen_caff
        n_drink = len(chosen_drinks)

        excl_main_name, excl_main_code = random.choice(chosen_mains)
        valid_mains = [(name, code) for name, code in chosen_mains if code != excl_main_code]

        main_list_str = ', '.join('%s (kí hiệu $%s$)' % (name, code) for name, code in chosen_mains)
        drink_list_str = ', '.join('%s (kí hiệu $%s$)' % (name, code) for name, code in chosen_drinks)

        all_combo = ['(%s; %s)' % (m_code, u_code) for _, m_code in chosen_mains for _, u_code in chosen_drinks]
        tl = ['(%s; %s)' % (m_code, u_code) for _, m_code in valid_mains for _, u_code in chosen_noncaff]
        total_combo = n_main * n_drink
        total_tl = len(tl)

        valid_main_text = ' hoặc '.join('%s ($%s$)' % (name, code) for name, code in valid_mains)
        valid_drink_text = ' hoặc '.join('%s ($%s$)' % (name, code) for name, code in chosen_noncaff)
        caff_names_text = ' và '.join(name for name, _ in chosen_caff)
        caff_codes_text = ' và '.join('$%s$' % code for _, code in chosen_caff)

        noidungcauhoi = (
            'Một quán ăn sáng phục vụ $%s$ món chính: %s và $%s$ loại đồ uống: %s. '
            'Một khách hàng chọn ngẫu nhiên một suất ăn sáng gồm $1$ món chính và $1$ đồ uống.\\\\\n'
            'a) Liệt kê tất cả các thực đơn có thể chọn dưới dạng cặp (món chính; đồ uống). Có bao nhiêu kết quả có thể?\\\\\n'
            'b) Tìm các kết quả thuận lợi cho biến cố $P$: ``Khách hàng không chọn %s và đồ uống được chọn không chứa caffeine (loại trừ %s)\'\'.'
        ) % (n_main, main_list_str, n_drink, drink_list_str, excl_main_name, caff_names_text)

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Mỗi món chính có thể kết hợp với $%s$ loại đồ uống nên có $%s \\cdot %s = %s$ thực đơn có thể chọn là:\\\\\n'
            '$%s$.\n'
            '\\item Theo điều kiện biến cố $P$:\n'
            '\\begin{itemize}\n'
            '\\item Không chọn %s ($%s$) nên món chính chỉ có thể là %s.\n'
            '\\item Đồ uống không chứa caffeine (loại trừ %s) nên đồ uống chỉ có thể là %s.\n'
            '\\end{itemize}\n'
            'Vậy các kết quả thuận lợi cho biến cố $P$ là: $%s$ (có $%s$ kết quả thuận lợi).\n'
            '\\end{enumEX}'
        ) % (n_drink, n_main, n_drink, total_combo, '; '.join(all_combo), excl_main_name, excl_main_code, valid_main_text, caff_codes_text, valid_drink_text, '; '.join(tl), total_tl)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
